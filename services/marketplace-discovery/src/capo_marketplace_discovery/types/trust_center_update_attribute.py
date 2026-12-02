"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterUpdateAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_marketplace_discovery.types.non_empty_string


class TrustCenterUpdateAttribute(TypedDict, closed=True):
    title: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The update title.</p>"""
    description: "str"
    """<p>The update description.</p>"""
    published_time: "datetime.datetime"
    """<p>The time when the update was published.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TrustCenterUpdateAttribute) -> dict:
    out: dict = {}
    out["title"] = value["title"]
    out["description"] = value["description"]
    import capo_marketplace_discovery.types._prelude.timestamp

    out["publishedTime"] = (
        capo_marketplace_discovery.types._prelude.timestamp.serialize_json(
            value["published_time"]
        )
    )
    return out


def deserialize_json(data: dict) -> TrustCenterUpdateAttribute:
    out: TrustCenterUpdateAttribute = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("publishedTime") is not None:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["published_time"] = (
            capo_marketplace_discovery.types._prelude.timestamp.deserialize_json(
                data["publishedTime"]
            )
        )
    else:
        import datetime

        out["published_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
