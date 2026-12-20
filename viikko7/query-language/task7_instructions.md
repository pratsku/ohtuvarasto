# Task 7: Query language parser

Extend the existing query-language project so that queries can be written as strings and converted into matchers.

## Requirements

Support these expressions:

- `team = XXX`
- `<attribute> >= <number>`
- `<attribute> < <number>`

Support combining expressions with:
- `and`
- `or`

The `and` operator must have higher precedence than `or`.

## Examples

The following query:

```python
parse("team = NYR and goals >= 10 and goals < 20")
```

should return the same 3 players as the corresponding QueryBuilder query from Task 5.

The following query:

```python
parse("team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50")
```

should return the same 9 players as the corresponding QueryBuilder query from Task 6.

## Implementation instructions

1. Study the existing matcher classes and QueryBuilder before making changes.
2. Reuse the existing QueryBuilder and matcher logic. Do not unnecessarily reimplement it.
3. Create a parser that converts query strings into the appropriate matchers.
4. Write unit tests for the supported syntax, operator precedence, and invalid input.
5. Split the implementation into small steps that can be tested independently.
6. Keep the implementation simple and consistent with the existing project style.
