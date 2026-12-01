import argparse
from fractions import Fraction
import hashlib
import json
from math import comb
from pathlib import Path


PRIMES = [2, 3, 5, 7, 11]
FAMILIES = {
    'A181082': ('binomial', (1, 2, 0), 'A181083'),
    'A181080': ('binomial', (1, 0, 1), 'A181081'),
    'A181084': ('binomial', (1, 2, 1), 'A181085'),
    'A181070': ('binomial', (0, 1, 1), 'A181071'),
    'A166894': ('binomial', (1, 1, 0), 'A166895'),
    'A181074': ('negative-binomial', (0, 1, 1), 'A181075'),
    'A181076': ('negative-binomial', (1, 0, 0), 'A181077'),
    'A181078': ('negative-binomial', (1, 1, -1), 'A181079'),
}


def digest(values):
    data = json.dumps(values, sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(data).hexdigest()


def valuation(value, prime):
    assert value > 0
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return exponent


def base_exponent(mode, parameters, upper, lower):
    left, right, shift = parameters
    if mode == 'binomial':
        return comb(upper, lower), left * (upper - lower) + right * lower + shift
    return comb(upper + lower - 1, lower), left * upper + right * lower + shift


def logarithm(mode, parameters, degree):
    result = [Fraction(0) for index in range(degree + 1)]
    for upper in range(1, degree + 1):
        limit = min(upper, degree - upper) if mode == 'binomial' else degree - upper
        for lower in range(limit + 1):
            base, exponent = base_exponent(mode, parameters, upper, lower)
            assert exponent >= 0
            result[upper + lower] += Fraction(base ** exponent, upper)
    return result


def exponential(logarithmic):
    ghost = [index * value for index, value in enumerate(logarithmic)]
    coefficients = [Fraction(1)]
    for degree in range(1, len(logarithmic)):
        coefficients.append(sum(ghost[index] * coefficients[degree - index]
                                for index in range(1, degree + 1)) / degree)
    return coefficients, ghost


def direct_exponential(logarithmic):
    degree = len(logarithmic) - 1
    power = [Fraction(1)] + [Fraction(0)] * degree
    result = power.copy()
    factorial = 1
    for exponent in range(1, degree + 1):
        power = [sum(power[index - offset] * logarithmic[offset]
                     for offset in range(1, index + 1)) for index in range(degree + 1)]
        factorial *= exponent
        result = [value + term / factorial for value, term in zip(result, power)]
    return result


def euler_product(ghost):
    degree = len(ghost) - 1
    exponents = [0] * (degree + 1)
    coefficients = [1] + [0] * degree
    for index in range(1, degree + 1):
        numerator = ghost[index] - sum(divisor * exponents[divisor]
                                      for divisor in range(1, index) if index % divisor == 0)
        exponent = numerator / index
        assert exponent.denominator == 1
        exponents[index] = int(exponent)
        factor = [1]
        for power in range(1, degree // index + 1):
            term = Fraction(factor[-1] * (exponents[index] + power - 1), power)
            assert term.denominator == 1
            factor.append(int(term))
        coefficients = [sum(coefficients[position - index * power] * factor[power]
                            for power in range(position // index + 1))
                        for position in range(degree + 1)]
    return coefficients, exponents


def array_checks(mode, parameters, maximum_upper, maximum_lower=None):
    divisibility = 0
    scaling = 0
    for upper in range(1, maximum_upper + 1):
        limit = upper if mode == 'binomial' else maximum_lower
        for lower in range(limit + 1):
            base, exponent = base_exponent(mode, parameters, upper, lower)
            assert lower * pow(base, exponent, upper) % upper == 0
            divisibility += 1
            for prime in PRIMES:
                modulus = prime ** (valuation(upper, prime) + 1)
                scaled_base, scaled_exponent = base_exponent(
                    mode, parameters, prime * upper, prime * lower)
                assert (scaled_base - base) % modulus == 0
                assert pow(scaled_base, scaled_exponent, modulus) == pow(base, exponent, modulus)
                scaling += 1
    return divisibility, scaling


def verify(folder):
    references = json.loads((folder / 'source-values.json').read_text())
    reports = {}
    comparisons = []
    total_ghost = 0
    for identifier, (mode, parameters, companion) in FAMILIES.items():
        logarithmic = logarithm(mode, parameters, 70)
        coefficients, ghost = exponential(logarithmic)
        assert all(value.denominator == 1 and value >= 0 for value in coefficients)
        assert all(value.denominator == 1 for value in ghost)
        product, exponents = euler_product(ghost)
        assert product == coefficients
        assert direct_exponential(logarithmic[:17]) == coefficients[:17]
        for sequence, actual in [(identifier, coefficients), (companion, ghost)]:
            row = references[sequence]
            for index, value in row['values']:
                assert actual[index] == int(value, 16), (sequence, index)
            comparisons.append({'sequence': sequence, 'matched_values': len(row['values']),
                                'first_index': row['values'][0][0],
                                'last_index': row['values'][-1][0], 'source_url': row['source_url']})
        for prime in PRIMES:
            for index in range(1, 70 // prime + 1):
                assert (ghost[prime * index] - ghost[index]) % prime ** (valuation(index, prime) + 1) == 0
                total_ghost += 1
        divisibility, scaling = array_checks(mode, parameters, 24, 24)
        reports[identifier] = {
            'parameters': parameters, 'base': mode, 'degrees': [0, 70],
            'coefficient_sha256': digest([int(value) for value in coefficients]),
            'euler_exponent_sha256': digest(exponents),
            'direct_exponential_degrees': [0, 16],
            'divisibility_comparisons': divisibility, 'prime_scaling_comparisons': scaling,
            'prefix_through_degree_six': [str(value) for value in coefficients[:7]],
        }
    sharp_triples = [(left, right, shift) for left in range(5) for right in range(5)
                     for shift in range(3) if shift >= 1 or left + right >= 2]
    sharp_divisibility = 0
    sharp_scaling = 0
    for parameters in sharp_triples:
        coefficients, ghost = exponential(logarithm('binomial', parameters, 16))
        assert all(value.denominator == 1 and value >= 0 for value in coefficients)
        assert euler_product(ghost)[0] == coefficients
        divisibility, scaling = array_checks('binomial', parameters, 24)
        sharp_divisibility += divisibility
        sharp_scaling += scaling
    exclusions = []
    for parameters, degree, expected in [((0, 0, 0), 3, Fraction(5, 2)),
                                         ((1, 0, 0), 6, Fraction(327, 2)),
                                         ((0, 1, 0), 6, Fraction(45, 2))]:
        logarithmic = logarithm('binomial', parameters, degree)
        coefficients, ghost = exponential(logarithmic)
        assert coefficients[degree] == expected
        assert all(value.denominator == 1 for value in coefficients[:degree])
        assert direct_exponential(logarithmic) == coefficients
        exclusions.append({'parameters': parameters, 'first_nonintegral_degree': degree,
                           'coefficient': str(expected), 'ghost_prefix': [str(value) for value in ghost[1:]],
                           'coefficient_prefix': [str(value) for value in coefficients[1:]]})
    logarithmic = logarithm('negative-binomial', (0, 1, 0), 6)
    coefficients, ghost = exponential(logarithmic)
    assert coefficients[6] == Fraction(1481, 2)
    assert all(value.denominator == 1 for value in coefficients[:6])
    assert direct_exponential(logarithmic) == coefficients
    correct_ghost = exponential(logarithm('negative-binomial', (1, 1, -1), 4))[1][4]
    incorrect_ghost = exponential(logarithm('negative-binomial', (1, 0, 0), 4))[1][4]
    assert correct_ghost == 95 and incorrect_ghost == 59
    other_correct_ghost = exponential(logarithm('negative-binomial', (0, 1, 1), 4))[1][4]
    assert other_correct_ghost == 71
    return {
        'schema_version': 1, 'arithmetic': 'exact integers and rational numbers; no rounding',
        'status': 'pass', 'families': reports, 'source_comparisons': comparisons,
        'source_values_matched': sum(row['matched_values'] for row in comparisons),
        'primes': PRIMES, 'array_upper_range': [1, 24],
        'binomial_lower_range': '0 <= k <= n', 'negative_binomial_lower_range': [0, 24],
        'ghost_congruence_comparisons': total_ghost,
        'sharp_parameter_checks': {'parameters': sharp_triples, 'degrees': [0, 16],
                                   'divisibility_comparisons': sharp_divisibility,
                                   'prime_scaling_comparisons': sharp_scaling},
        'excluded_parameters': exclusions,
        'A181074_comparison': {'first_nonintegral_degree': 6, 'coefficient': str(coefficients[6]),
                               'ghost_prefix': [str(value) for value in ghost[1:]],
                               'coefficient_prefix': [str(value) for value in coefficients[1:]]},
        'A181079_companion': {'correct': 'A181078', 'incorrect': 'A181076',
                             'degree': 4, 'correct_ghost': 95, 'incorrect_ghost': 59},
        'A181075_companion': {'correct': 'A181074', 'incorrect': 'A181076',
                             'degree': 4, 'correct_ghost': 71, 'incorrect_ghost': 59},
        'coverage': 'Finite coefficient, Euler-product, divisibility and congruence checks. '
                    'The unbounded conclusions have written proofs in note.tex.',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    arguments = parser.parse_args()
    result = json.dumps(verify(Path(__file__).resolve().parent), indent=2, sort_keys=True) + '\n'
    if arguments.output:
        arguments.output.write_text(result)
    else:
        print(result, end='')
