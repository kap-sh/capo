"""Generated from Smithy shape ``com.amazonaws.cloudformation#TypeFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.category
    import capo_cloudformation.types.publisher_id
    import capo_cloudformation.types.type_name_prefix


class TypeFilters(TypedDict, closed=True):
    category: NotRequired["capo_cloudformation.types.category.Category"]
    """<p>The category of extensions to return.</p> <dl> <dt> REGISTERED </dt> <dd> <p>Private extensions that have been registered for this account and Region.</p> </dd> <dt> ACTIVATED </dt> <dd> <p>Public extensions that have been activated for this account and Region.</p> </dd> <dt> THIRD_PARTY </dt> <dd> <p>Extensions available for use from publishers other than Amazon. This includes:</p> <ul> <li> <p>Private extensions registered in the account.</p> </li> <li> <p>Public extensions from publishers other than Amazon, whether activated or not.</p> </li> </ul> </dd> <dt> AWS_TYPES </dt> <dd> <p>Extensions available for use from Amazon.</p> </dd> <dt> AWS_MANAGED </dt> <dd> <p>Hooks managed by Amazon. Use with <code>Type</code> set to <code>HOOK</code> and <code>Visibility</code> set to <code>PUBLIC</code>.</p> </dd> </dl>"""
    publisher_id: NotRequired["capo_cloudformation.types.publisher_id.PublisherId"]
    """<p>The id of the publisher of the extension.</p> <p>Extensions published by Amazon aren't assigned a publisher ID. Use the <code>AWS_TYPES</code> category to specify a list of types published by Amazon.</p>"""
    type_name_prefix: NotRequired[
        "capo_cloudformation.types.type_name_prefix.TypeNamePrefix"
    ]
    """<p>A prefix to use as a filter for results.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TypeFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "category" in value:
        import capo_cloudformation.types.category

        capo_cloudformation.types.category._serialize_query(
            value["category"], pairs, f"{key_prefix}Category"
        )
    if "publisher_id" in value:
        pairs.append((f"{key_prefix}PublisherId", str(value["publisher_id"])))
    if "type_name_prefix" in value:
        pairs.append((f"{key_prefix}TypeNamePrefix", str(value["type_name_prefix"])))
