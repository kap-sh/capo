"""Generated from Smithy shape ``com.amazonaws.glue#BasicAuthenticationProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connector_property


class BasicAuthenticationProperties(TypedDict, closed=True):
    username: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The username property name to use for Basic authentication credentials.</p>"""
    password: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The password property name to use for Basic authentication credentials.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BasicAuthenticationProperties) -> dict:
    out: dict = {}
    if "username" in value:
        import capo_glue.types.connector_property

        out["Username"] = capo_glue.types.connector_property._serialize_aws_json_1_1(
            value["username"]
        )
    if "password" in value:
        import capo_glue.types.connector_property

        out["Password"] = capo_glue.types.connector_property._serialize_aws_json_1_1(
            value["password"]
        )
    return out
