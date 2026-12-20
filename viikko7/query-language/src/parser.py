import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(r"\s*(>=|=|<|-?\d+|[A-Za-z_][A-Za-z0-9_]*)")
_NUMBER_PATTERN = re.compile(r"-?\d+")
_NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}


def _tokenize(query):
    tokens = []
    position = 0

    while position < len(query):
        if query[position:].isspace():
            break

        match = _TOKEN_PATTERN.match(query, position)
        if match is None:
            raise ValueError(f"Invalid query syntax at position {position}")

        tokens.append(match.group(1))
        position = match.end()

    return tokens


def _parse_predicate(tokens, position):
    if position + 2 >= len(tokens):
        raise ValueError("Incomplete predicate")

    attribute, operator, value = tokens[position:position + 3]

    if attribute == "team":
        if operator != "=" or value in {"and", "or"} or _NUMBER_PATTERN.fullmatch(value):
            raise ValueError("Team predicates must have the form 'team = <team>'")
        return ("team", value), position + 3

    if attribute not in _NUMERIC_ATTRIBUTES:
        raise ValueError(f"Unsupported attribute: {attribute}")
    if operator not in {">=", "<"}:
        raise ValueError(f"Unsupported operator for {attribute}: {operator}")
    if _NUMBER_PATTERN.fullmatch(value) is None:
        raise ValueError(f"Expected an integer value for {attribute}")

    return (attribute, operator, int(value)), position + 3


def parse(query):
    """Convert a query string into a matcher."""
    if not isinstance(query, str):
        raise ValueError("Query must be a string")

    tokens = _tokenize(query)
    if not tokens:
        raise ValueError("Query cannot be empty")

    groups = []
    current_group = []
    position = 0

    while position < len(tokens):
        predicate, position = _parse_predicate(tokens, position)
        current_group.append(predicate)

        if position == len(tokens):
            break

        boolean_operator = tokens[position]
        if boolean_operator not in {"and", "or"}:
            raise ValueError(f"Expected 'and' or 'or', got: {boolean_operator}")
        position += 1

        if position == len(tokens):
            raise ValueError(f"Query cannot end with '{boolean_operator}'")

        if boolean_operator == "or":
            groups.append(current_group)
            current_group = []

    groups.append(current_group)

    group_matchers = []
    for group in groups:
        builder = QueryBuilder()
        for predicate in group:
            if predicate[0] == "team":
                builder = builder.plays_in(predicate[1])
            elif predicate[1] == ">=":
                builder = builder.has_at_least(predicate[2], predicate[0])
            else:
                builder = builder.has_fewer_than(predicate[2], predicate[0])
        group_matchers.append(builder.build())

    if len(group_matchers) == 1:
        return group_matchers[0]

    return QueryBuilder().one_of(*group_matchers).build()
