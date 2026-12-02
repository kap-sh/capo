"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingBadgeType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a listing badge. This field has one of the following values:</p> <dl> <dt>AWS_FREE_TIER</dt> <dd> <p>The listing is eligible for the AWS Free Tier.</p> </dd> <dt>DEPLOYED_ON_AWS</dt> <dd> <p>The products in the listing are deployed on AWS infrastructure.</p> </dd> <dt>FREE_TRIAL</dt> <dd> <p>The listing offers a free trial.</p> </dd> <dt>MULTI_PRODUCT</dt> <dd> <p>The listing is a multi-product solution.</p> </dd> <dt>QUICK_LAUNCH</dt> <dd> <p>The listing supports Quick Launch, an AWS Marketplace deployment option that reduces the time, resources, and steps required to configure, deploy, and launch the software.</p> </dd> </dl>"""
ListingBadgeType: TypeAlias = Literal[
    "AWS_FREE_TIER",
    "FREE_TRIAL",
    "DEPLOYED_ON_AWS",
    "QUICK_LAUNCH",
    "MULTI_PRODUCT",
]


# --- restJson1 ser/de ---
def serialize_json(value: ListingBadgeType) -> str:
    return value


def deserialize_json(data: str) -> ListingBadgeType:
    return cast(ListingBadgeType, data)
