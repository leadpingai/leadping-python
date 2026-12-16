from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .blog_social_post import BlogSocialPost

@dataclass
class BlogArticleResponse(AdditionalDataHolder, Parsable):
    """
    Published article content, author, publication dates and search metadata.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Public display name of the article author, when provided.
    author_name: Optional[str] = None
    # Editorial category assigned to the article, when present.
    category: Optional[str] = None
    # Saved article body before server-side rendering.
    content: Optional[str] = None
    # UTC timestamp of the most recent editorial content update.
    content_updated_at: Optional[datetime.datetime] = None
    # Alternative text describing the cover image.
    cover_image_alt: Optional[str] = None
    # The processed cover image height in pixels, when known.
    cover_image_height: Optional[int] = None
    # URL of the article's cover image, when available.
    cover_image_url: Optional[str] = None
    # The processed cover image width in pixels, when known.
    cover_image_width: Optional[int] = None
    # UTC timestamp when the article was created.
    created_at: Optional[datetime.datetime] = None
    # Short plain-language preview of the article.
    excerpt: Optional[str] = None
    # Unique Leadping identifier of the blog article.
    id: Optional[str] = None
    # The latest background image processing failure, when present.
    image_processing_error: Optional[str] = None
    # Whether saved image references are awaiting Engine processing.
    images_processing: Optional[bool] = None
    # Whether the article is selected for featured placement.
    is_featured: Optional[bool] = None
    # Whether the article is currently published and available to public readers.
    is_published: Optional[bool] = None
    # UTC timestamp when the article last changed from unpublished to published.
    last_published_at: Optional[datetime.datetime] = None
    # Optional article description used in search-engine metadata.
    meta_description: Optional[str] = None
    # UTC timestamp when the article was last modified.
    modified_at: Optional[datetime.datetime] = None
    # UTC publication timestamp shown for the article, when set.
    published_at: Optional[datetime.datetime] = None
    # Server-rendered and sanitized HTML for displaying the article.
    rendered_html: Optional[str] = None
    # Optional title used in search-engine metadata.
    seo_title: Optional[str] = None
    # Whether to create a Facebook post after publication.
    share_on_facebook: Optional[bool] = None
    # Whether to create a Instagram post after publication.
    share_on_instagram: Optional[bool] = None
    # Whether to create a LinkedIn post after publication.
    share_on_linked_in: Optional[bool] = None
    # Whether to create a X post after publication.
    share_on_x: Optional[bool] = None
    # URL slug used to retrieve the published article.
    slug: Optional[str] = None
    # Publication attempts and provider post identifiers for each social platform.
    social_posts: Optional[list[BlogSocialPost]] = None
    # Public title of the article.
    title: Optional[str] = None
    # UTC timestamp when the article last changed from published to unpublished.
    unpublished_at: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BlogArticleResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BlogArticleResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BlogArticleResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .blog_social_post import BlogSocialPost

        from .blog_social_post import BlogSocialPost

        fields: dict[str, Callable[[Any], None]] = {
            "authorName": lambda n : setattr(self, 'author_name', n.get_str_value()),
            "category": lambda n : setattr(self, 'category', n.get_str_value()),
            "content": lambda n : setattr(self, 'content', n.get_str_value()),
            "contentUpdatedAt": lambda n : setattr(self, 'content_updated_at', n.get_datetime_value()),
            "coverImageAlt": lambda n : setattr(self, 'cover_image_alt', n.get_str_value()),
            "coverImageHeight": lambda n : setattr(self, 'cover_image_height', n.get_int_value()),
            "coverImageUrl": lambda n : setattr(self, 'cover_image_url', n.get_str_value()),
            "coverImageWidth": lambda n : setattr(self, 'cover_image_width', n.get_int_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "excerpt": lambda n : setattr(self, 'excerpt', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "imageProcessingError": lambda n : setattr(self, 'image_processing_error', n.get_str_value()),
            "imagesProcessing": lambda n : setattr(self, 'images_processing', n.get_bool_value()),
            "isFeatured": lambda n : setattr(self, 'is_featured', n.get_bool_value()),
            "isPublished": lambda n : setattr(self, 'is_published', n.get_bool_value()),
            "lastPublishedAt": lambda n : setattr(self, 'last_published_at', n.get_datetime_value()),
            "metaDescription": lambda n : setattr(self, 'meta_description', n.get_str_value()),
            "modifiedAt": lambda n : setattr(self, 'modified_at', n.get_datetime_value()),
            "publishedAt": lambda n : setattr(self, 'published_at', n.get_datetime_value()),
            "renderedHtml": lambda n : setattr(self, 'rendered_html', n.get_str_value()),
            "seoTitle": lambda n : setattr(self, 'seo_title', n.get_str_value()),
            "shareOnFacebook": lambda n : setattr(self, 'share_on_facebook', n.get_bool_value()),
            "shareOnInstagram": lambda n : setattr(self, 'share_on_instagram', n.get_bool_value()),
            "shareOnLinkedIn": lambda n : setattr(self, 'share_on_linked_in', n.get_bool_value()),
            "shareOnX": lambda n : setattr(self, 'share_on_x', n.get_bool_value()),
            "slug": lambda n : setattr(self, 'slug', n.get_str_value()),
            "socialPosts": lambda n : setattr(self, 'social_posts', n.get_collection_of_object_values(BlogSocialPost)),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
            "unpublishedAt": lambda n : setattr(self, 'unpublished_at', n.get_datetime_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("authorName", self.author_name)
        writer.write_str_value("category", self.category)
        writer.write_str_value("content", self.content)
        writer.write_datetime_value("contentUpdatedAt", self.content_updated_at)
        writer.write_str_value("coverImageAlt", self.cover_image_alt)
        writer.write_int_value("coverImageHeight", self.cover_image_height)
        writer.write_str_value("coverImageUrl", self.cover_image_url)
        writer.write_int_value("coverImageWidth", self.cover_image_width)
        writer.write_datetime_value("createdAt", self.created_at)
        writer.write_str_value("excerpt", self.excerpt)
        writer.write_str_value("id", self.id)
        writer.write_str_value("imageProcessingError", self.image_processing_error)
        writer.write_bool_value("imagesProcessing", self.images_processing)
        writer.write_bool_value("isFeatured", self.is_featured)
        writer.write_bool_value("isPublished", self.is_published)
        writer.write_datetime_value("lastPublishedAt", self.last_published_at)
        writer.write_str_value("metaDescription", self.meta_description)
        writer.write_datetime_value("modifiedAt", self.modified_at)
        writer.write_datetime_value("publishedAt", self.published_at)
        writer.write_str_value("renderedHtml", self.rendered_html)
        writer.write_str_value("seoTitle", self.seo_title)
        writer.write_bool_value("shareOnFacebook", self.share_on_facebook)
        writer.write_bool_value("shareOnInstagram", self.share_on_instagram)
        writer.write_bool_value("shareOnLinkedIn", self.share_on_linked_in)
        writer.write_bool_value("shareOnX", self.share_on_x)
        writer.write_str_value("slug", self.slug)
        writer.write_collection_of_object_values("socialPosts", self.social_posts)
        writer.write_str_value("title", self.title)
        writer.write_datetime_value("unpublishedAt", self.unpublished_at)
        writer.write_additional_data_value(self.additional_data)
    

