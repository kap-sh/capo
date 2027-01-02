"""Generated from Smithy shape ``com.amazonaws.mwaa#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.environment_arn


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_mwaa.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of the Amazon MWAA environment. For example, <code>arn:aws:airflow:us-east-1:123456789012:environment/MyMWAAEnvironment</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
