# Query language

The query language filters players using team and numeric-stat predicates.

## Syntax

Supported predicates are:

```text
team = <team>
<attribute> >= <integer>
<attribute> < <integer>
```

Numeric attributes are `goals`, `assists`, and `points`. `points` is the
player's goals-plus-assists value. Predicates can be combined with lowercase
`and` and `or`; whitespace may appear between tokens.

Examples:

```python
parse("team = NYR and goals >= 10 and goals < 20")
parse("team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50")
```

Unsupported or malformed input, such as an unknown attribute or an incomplete
predicate, raises `ValueError`.

## Combining predicates

`and` has higher precedence than `or`. Therefore:

```text
A and B or C and D
```

is interpreted as:

```text
(A and B) or (C and D)
```

The language does not require parentheses: the parser forms AND groups first,
then combines those groups with OR.

## Parsing and matcher construction

The public `parse(query)` function in `src/parser.py` tokenizes the input,
checks the token sequence and supported predicates, and only then builds
matchers. It creates a `QueryBuilder` for each AND group and converts its
predicates into the corresponding builder calls. A single group is returned
directly; multiple groups are combined with `QueryBuilder.one_of()`.

The result is a matcher whose `test(player)` method can be used to filter
players, for example with `Statistics.matches()`.

## Architecture

`parser.py` translates query text into builder operations; it does not
reimplement player matching. `QueryBuilder` assembles the existing matcher
objects: `plays_in()` creates `PlaysIn`, numeric methods create `HasAtLeast`
or `HasFewerThan`, and `one_of()` creates an `Or`. `build()` combines the
builder's matchers with `And`.

```mermaid
flowchart TD
    A["parse(query)"] --> B["Tokenize"]
    B --> C["Validate all tokens and predicates"]
    C --> D["Split into OR groups"]
    D --> E["Build each AND group with QueryBuilder"]
    E --> F{"Multiple groups?"}
    F -- No --> G["Return the group matcher"]
    F -- Yes --> H["QueryBuilder.one_of(group matchers).build()"]
    H --> I["Return combined matcher"]
    G --> J["Matcher.test(player)"]
    I --> J
```

```mermaid
classDiagram
    class parser_py {
        +parse(query)
    }
    class QueryBuilder {
        +plays_in(team)
        +has_at_least(value, attr)
        +has_fewer_than(value, attr)
        +one_of(matchers)
        +build()
    }
    class And
    class Or
    class PlaysIn
    class HasAtLeast
    class HasFewerThan
    class All

    parser_py ..> QueryBuilder : builds groups
    QueryBuilder ..> PlaysIn : plays_in()
    QueryBuilder ..> HasAtLeast : has_at_least()
    QueryBuilder ..> HasFewerThan : has_fewer_than()
    QueryBuilder ..> Or : one_of()
    QueryBuilder ..> And : build()
    QueryBuilder ..> All : build() when empty
    And o-- PlaysIn : contains matchers
    And o-- HasAtLeast : contains matchers
    And o-- HasFewerThan : contains matchers
    And o-- Or : contains OR groups
    Or o-- And : contains groups
```
