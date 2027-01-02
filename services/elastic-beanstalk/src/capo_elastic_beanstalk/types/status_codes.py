"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#StatusCodes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.nullable_integer


class StatusCodes(TypedDict, closed=True):
    status2xx: NotRequired[
        "capo_elastic_beanstalk.types.nullable_integer.NullableInteger"
    ]
    """<p>The percentage of requests over the last 10 seconds that resulted in a 2xx (200, 201, etc.) status code.</p>"""
    status3xx: NotRequired[
        "capo_elastic_beanstalk.types.nullable_integer.NullableInteger"
    ]
    """<p>The percentage of requests over the last 10 seconds that resulted in a 3xx (300, 301, etc.) status code.</p>"""
    status4xx: NotRequired[
        "capo_elastic_beanstalk.types.nullable_integer.NullableInteger"
    ]
    """<p>The percentage of requests over the last 10 seconds that resulted in a 4xx (400, 401, etc.) status code.</p>"""
    status5xx: NotRequired[
        "capo_elastic_beanstalk.types.nullable_integer.NullableInteger"
    ]
    """<p>The percentage of requests over the last 10 seconds that resulted in a 5xx (500, 501, etc.) status code.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StatusCodes:
    out: StatusCodes = {}  # type: ignore[typeddict-item]
    child_status2xx = el.find("Status2xx")
    if child_status2xx is not None:
        out["status2xx"] = int(child_status2xx.text or "")
    child_status3xx = el.find("Status3xx")
    if child_status3xx is not None:
        out["status3xx"] = int(child_status3xx.text or "")
    child_status4xx = el.find("Status4xx")
    if child_status4xx is not None:
        out["status4xx"] = int(child_status4xx.text or "")
    child_status5xx = el.find("Status5xx")
    if child_status5xx is not None:
        out["status5xx"] = int(child_status5xx.text or "")
    return out
