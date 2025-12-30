from django.contrib import admin
from .models import UserProfile, Follow, City, HashTage, Post, PostContent, PostLike, Review, ReviewLike
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin
from nested_inline.admin import NestedStackedInline, NestedModelAdmin


@admin.register(HashTage, Review)
class ProductAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


class PostContentInline(admin.TabularInline):
    model = PostContent
    extra = 1



@admin.register(Post)
class ProductAdmin(TranslationAdmin):
    inlines = [PostContentInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }



admin.site.register(UserProfile)
admin.site.register(Follow)
admin.site.register(City)
admin.site.register(PostLike)
admin.site.register(ReviewLike)