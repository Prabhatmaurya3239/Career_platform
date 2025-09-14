from django import template

register = template.Library()

@register.filter
def get_stream_color(stream):
    mapping = {
        "science": "primary",
        "arts": "success",
        "commerce": "warning",
    }
    return mapping.get(stream.lower(), "secondary")
