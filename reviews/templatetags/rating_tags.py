from django import template

register = template.Library()


@register.filter()
def stars(star):
    try:
        stars = []
        for i in range(int(star)):
            stars.append(i + 1)
        return stars
    except:
        return 0
