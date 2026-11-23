import unittest
from dataclasses import dataclass
from fractions import Fraction
from math import isclose, sqrt
from operator import add, mul, sub

from vector import Vec

F = Fraction


@dataclass(frozen=True)
class Polynomial:
    """Liniear polnomial (kx + b) test fixture"""

    constant: Fraction
    linear: Fraction

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented
        return Polynomial(
            self.constant + other.constant,
            self.linear + other.linear,
        )

    def __neg__(self):
        return Polynomial(-self.constant, -self.linear)

    def __rmul__(self, scalar):
        if not isinstance(scalar, (int, Fraction)):
            return NotImplemented
        return Polynomial(scalar * self.constant, scalar * self.linear)


class VecTests(unittest.TestCase):
    def test_basic_arithmetic(self):
        v, w = Vec(3, 2), Vec(1, 1)
        self.assertEqual(v + w, Vec(4, 3))
        self.assertEqual(v - w, Vec(2, 1))
        self.assertEqual(-v, Vec(-3, -2))
        self.assertEqual(v * 2, Vec(6, 4))
        self.assertEqual(2 * v, Vec(6, 4))

    def test_access_and_equality(self):
        v = Vec(3, 2)
        self.assertEqual(len(v), 2)
        self.assertEqual(tuple(v), (3, 2))
        self.assertEqual(v[0], 3)
        self.assertEqual(v[-1], 2)
        self.assertEqual(repr(v), "Vec(3, 2)")
        self.assertEqual(v, Vec(3, 2))
        self.assertNotEqual(v, Vec(2, 3))
        self.assertNotEqual(v, Vec(3, 2, 0))
        self.assertNotEqual(v, [3, 2])
        for index in (2, -3):
            with self.assertRaises(IndexError):
                v[index]
        with self.assertRaises(TypeError):
            v[0] = 99
        self.assertEqual(v, Vec(3, 2))

    def test_empty_vector(self):
        v = Vec()
        self.assertEqual(len(v), 0)
        self.assertEqual(tuple(v), ())
        self.assertEqual(v + Vec(), Vec())
        self.assertEqual(v - Vec(), Vec())
        self.assertEqual(-v, Vec())
        self.assertEqual(2 * v, Vec())
        self.assertEqual(v * 2, Vec())
        self.assertEqual(v.magnitude(), 0.0)
        with self.assertRaises(IndexError):
            v[0]

    def test_fraction_arithmetic(self):
        v = Vec(F(1, 3), F(2, 5))
        w = Vec(F(1, 6), F(-1, 10))
        self.assertEqual(v + w, Vec(F(1, 2), F(3, 10)))
        self.assertEqual(v - w, Vec(F(1, 6), F(1, 2)))
        self.assertEqual(-v, Vec(F(-1, 3), F(-2, 5)))
        self.assertEqual(F(3, 2) * v, Vec(F(1, 2), F(3, 5)))
        self.assertEqual(v * F(3, 2), Vec(F(1, 2), F(3, 5)))
        for result in (v + w, v - w, -v, F(3, 2) * v, v * F(3, 2)):
            for component in result:
                self.assertIsInstance(component, Fraction)

    def test_polynomial_arithmetic(self):
        p = Polynomial(F(1), F(2))       # 1 + 2x
        q = Polynomial(F(3), F(-1))      # 3 - x
        v, w = Vec(p, q), Vec(q, p)
        total = Polynomial(F(4), F(1))
        self.assertEqual(v + w, Vec(total, total))
        self.assertEqual(
            v - w,
            Vec(Polynomial(F(-2), F(3)), Polynomial(F(2), F(-3))),
        )
        self.assertEqual(
            -v,
            Vec(Polynomial(F(-1), F(-2)), Polynomial(F(-3), F(1))),
        )
        scaled = Vec(
            Polynomial(F(1, 2), F(1)),
            Polynomial(F(3, 2), F(-1, 2)),
        )
        self.assertEqual(F(1, 2) * v, scaled)
        self.assertEqual(v * F(1, 2), scaled)

    def test_dimension_errors(self):
        for left_count, right_count in ((0, 1), (1, 0), (1, 2), (2, 1)):
            for operation in (add, sub):
                with self.subTest(
                    operation=operation.__name__,
                    counts=(left_count, right_count),
                ):
                    left = Vec(*range(left_count))
                    right = Vec(*range(right_count))
                    with self.assertRaises(ValueError) as error:
                        operation(left, right)
                    self.assertIn(str(left_count), str(error.exception))
                    self.assertIn(str(right_count), str(error.exception))

    def test_unsupported_operands(self):
        v, unknown = Vec(1, 2), object()
        cases = (
            (add, v, 3),
            (add, 3, v),
            (sub, v, 3),
            (sub, 3, v),
            (add, v, [1, 2]),
            (mul, v, unknown),
            (mul, unknown, v),
            (mul, v, Vec(3, 4)),
            (mul, Vec(), Vec()),
        )
        for operation, left, right in cases:
            with self.subTest(operation=operation.__name__, left=left, right=right):
                with self.assertRaises(TypeError):
                    operation(left, right)

    def test_operations_preserve_operands_and_return_new_vectors(self):
        cases = (
            (Vec(), Vec()),
            (Vec(3, 2), Vec(1, 1)),
            (Vec(F(1, 3), F(2, 5)), Vec(F(1, 6), F(-1, 10))),
            (Vec(Polynomial(F(1), F(2))), Vec(Polynomial(F(3), F(-1)))),
        )
        for v, w in cases:
            before_v, before_w = tuple(v), tuple(w)
            operations = (
                lambda: v + w,
                lambda: v - w,
                lambda: -v,
                lambda: 2 * v,
                lambda: v * 2,
                lambda: 1 * v,
                lambda: 0 * v,
            )
            for operation in operations:
                result = operation()
                self.assertIsInstance(result, Vec)
                self.assertIsNot(result, v)
                self.assertIsNot(result, w)
                self.assertEqual(tuple(v), before_v)
                self.assertEqual(tuple(w), before_w)

    def test_exact_vector_space_identities(self):
        component_sets = (
            tuple(F(n, 7) for n in range(1, 7)),
            tuple(Polynomial(F(n), F(7 - n)) for n in range(1, 7)),
        )
        a, b = F(2, 3), F(-4, 5)
        for components in component_sets:
            u = Vec(*components[:2])
            v = Vec(*components[2:4])
            w = Vec(*components[4:])
            zero = 0 * u
            self.assertEqual(u + v, v + u)
            self.assertEqual((u + v) + w, u + (v + w))
            self.assertEqual(u + zero, u)
            self.assertEqual(u + (-u), zero)
            self.assertEqual(u - u, zero)
            self.assertEqual(1 * u, u)
            self.assertEqual(a * u, u * a)
            self.assertEqual(a * (u + v), a * u + a * v)
            self.assertEqual((a + b) * u, a * u + b * u)
            self.assertEqual((a * b) * u, a * (b * u))

    def test_float_arithmetic_uses_approximate_comparisons(self):
        result = Vec(0.1, 0.2) + Vec(0.2, 0.1)
        self.assertEqual(len(result), 2)
        for actual, expected in zip(result, (0.3, 0.3)):
            self.assertTrue(
                isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12))
        # Vec equality must still follow exact component equality.
        self.assertNotEqual(Vec(0.1 + 0.2), Vec(0.3))

    def test_numeric_magnitude(self):
        cases = (
            (Vec(3, 4), 5.0),
            (Vec(0, 0), 0.0),
            (Vec(0.1, 0.2), sqrt(0.05)),
            (Vec(F(3, 5), F(4, 5)), 1.0),
            (Vec(3 + 4j), 5.0),
        )
        for v, expected in cases:
            before = tuple(v)
            self.assertTrue(
                isclose(v.magnitude(), expected, rel_tol=1e-12, abs_tol=1e-12)
            )
            self.assertEqual(tuple(v), before)

    def test_polynomial_magnitude_with_explicit_norm(self):
        v = Vec(Polynomial(F(3), F(4)), Polynomial(F(0), F(12)))
        before = tuple(v)

        def coefficient_norm(p):
            return sqrt(p.constant ** 2 + p.linear ** 2)

        # The fixture has no default abs() operation.
        with self.assertRaises(TypeError):
            v.magnitude()
        self.assertTrue(
            isclose(
                v.magnitude(component_norm=coefficient_norm),
                13.0,
                rel_tol=1e-12,
                abs_tol=1e-12,
            )
        )
        self.assertEqual(tuple(v), before)

    def test_component_norm_errors_propagate(self):
        def broken_norm(component):
            raise RuntimeError("component norm failed")

        with self.assertRaisesRegex(RuntimeError, "component norm failed"):
            Vec(1).magnitude(component_norm=broken_norm)
