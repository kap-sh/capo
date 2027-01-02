"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceCreditSpecificationListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.instance_credit_specification_request

InstanceCreditSpecificationListRequest: TypeAlias = list[
    "capo_ec2.types.instance_credit_specification_request.InstanceCreditSpecificationRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: InstanceCreditSpecificationListRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.instance_credit_specification_request

        capo_ec2.types.instance_credit_specification_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
