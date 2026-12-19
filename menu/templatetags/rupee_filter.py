from decimal import Decimal, InvalidOperation

from django import template

register = template.Library()


def _format_indian(integer_str):
    if len(integer_str) <= 3:
        return integer_str

    right = integer_str[-3:]
    left = integer_str[:-3]

    groups = []
    while len(left) > 2:
        groups.append(left[-2:])
        left = left[:-2]
    if left:
        groups.append(left)

    groups.reverse()
    return ",".join(groups) + "," + right


@register.filter(name="rupee")
def rupee(value):
    if value is None or value == "":
        return "₹0.00"

    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return "₹0.00"

    formatted = f"{amount:.2f}"

    integer_part, decimal_part = formatted.split(".")

    negative = integer_part.startswith("-")
    if negative:
        integer_part = integer_part[1:]

    grouped = _format_indian(integer_part)

    sign = "-" if negative else ""
    return f"₹{sign}{grouped}.{decimal_part}"
