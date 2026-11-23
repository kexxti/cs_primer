## In this exercise
you'll design and implement a basic class defining a mathematical vector. Your methods should support operations like adding two vectors, multiplying by a scalar, determining the magnitude of a vector, and any others you find interesting. As an additional goal, if using Python, you can take advantage of "magic methods" to define custom operations for use with standard operators like + and *, so for instance:

```python
v1 = Vec(3, 2)
v2 = Vec(1, 1)
assert v1 + v2 == Vec(4, 3)
assert v1 * 2 == Vec(6, 4)
```

While prior exercises like Tic-tac-toe and Refactor life have emphasized how object oriented programming tends to be overused, hopefully this one will give a little sense of when it can lead to tidy code organization.

## Note 
The exercise didn't set any boundaries for implementation details so I decided to extend implementation. 

See the spec I come up with down below.

## Specification

Implement a **fixed-size container with generic componentwise arithmetic**. The public behavior is defined below; the internal representation is your choice.

### 1. Construction and access

```python
v = Vec(3, 2)
```

- `Vec(*components)` preserves component order.
- `Vec()` is valid and represents the empty vector.
- Support `len(v)`, iteration, and integer indexing, including negative indices.
- Invalid indices raise `IndexError`.
- Components cannot be appended, removed, or reassigned
- `repr(v)` produces representation such as `Vec(3, 2)`.
- `copy()` [???](https://docs.python.org/3/library/copy.html)

If components of a vec are themselves objects, then `len(v)` might not equal the vector space's dimension.

### 2. Components

Components must belong to a compatible vector space and support:

| Expression | Meaning |
|---|---|
| `x + y` | Addition |
| `-x` | Additive inverse |
| `a * x` | Multiplication by a scalar |
| `x == y` | Equality producing a Boolean |

Callers are responsible for choosing compatible components and scalars.

### 3. Arithmetic

| Expression | Required behavior |
|---|---|
| `v + w` | Add corresponding components |
| `v - w` | Add each component to the negation of its counterpart |
| `-v` | Negate every component |
| `a * v` | Apply `a * component` to every component |
| `v * a` | Same meaning as `a * v` |

Addition and subtraction require equal component counts. Otherwise, raise `ValueError`, with a message identifying both counts.

All arithmetic returns a new `Vec`. 

Multiplication between two `Vec` instances is unsupported

### 4. Equality and unsupported operations

Two vectors are equal when they have equal component counts and all corresponding components compare equal.

```python
assert Vec(1, 2) == Vec(1, 2)
assert Vec(1, 2) != Vec(1, 2, 3)
assert Vec(1, 2) != [1, 2]
```

Equality uses component equality directly. Approximate comparison belongs in numerical checks.

Unsupported expressions such as `v + 3` must result in `TypeError`. Operator methods should return `NotImplemented` for operand kinds they do not support, following [Python's operator protocol](https://docs.python.org/3/reference/datamodel.html#emulating-numeric-types). Errors arising inside component operations should propagate.

### 5. Magnitude

```python
v.magnitude(component_norm=abs)
```

Define its result as:

$$
\sqrt{\sum_i N(v_i)^2}
$$

Here, `N` is the supplied component norm.

- The default, `abs`, supports ordinary real and complex numbers.
- Other component types may provide their own norm through the callable.
- The caller must supply a valid norm returning nonnegative real values.
- The empty vector has magnitude `0.0`.
- Unsupported norm operations propagate their errors.

### 6. Testing

 Run with `python3 -m unittest -v test_vec`. 

