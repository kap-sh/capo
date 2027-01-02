"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#DeliveryModel``."""

from typing import Literal, TypeAlias, cast

"""<p>A model that the partner uses to deliver the solution to the customer.</p>"""
DeliveryModel: TypeAlias = Literal[
    "SaaS or PaaS",
    "BYOL or AMI",
    "Managed Services",
    "Professional Services",
    "Resell",
    "Other",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeliveryModel) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> DeliveryModel:
    return cast(DeliveryModel, data)
