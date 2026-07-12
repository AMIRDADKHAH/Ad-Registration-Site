from django import template


register = template.Library()



@register.filter
def price_three_number(value):
    return f"{value:,}"