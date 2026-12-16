from django.db import models

class Note(models.Model):

    COLOURS = [
        ('yellow', 'Yellow'),
        ('pink', 'Pink'),
        ('blue', 'Blue'),
        ('green', 'Green'),
        ('purple', 'Purple'),
    ]

    CATEGORIES = [
        ('Personal', 'Personal'),
        ('College', 'College'),
        ('Work', 'Work'),
        ('Ideas', 'Ideas'),
        ('Shopping', 'Shopping'),
    ]

    title = models.CharField(max_length=200)
    content = models.TextField()

    colour = models.CharField(
        max_length=20,
        choices=COLOURS,
        default='yellow'
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORIES,
        default='Personal'
    )

    is_favourite = models.BooleanField(default=False)
    is_pinned = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False)

    reminder = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    