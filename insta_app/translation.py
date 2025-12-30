from .models import HashTage, Post, Review
from modeltranslation.translator import TranslationOptions,register

@register(HashTage)
class HashTageTranslationOptions(TranslationOptions):
    fields = ('hashtag_name', )

@register(Post)
class PostTranslationOptions(TranslationOptions):
    fields = ('description', )

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment', )
