"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ShiftCoveragesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.coverage_times
    import capo_ssm_contacts.types.day_of_week

ShiftCoveragesMap: TypeAlias = dict[
    "capo_ssm_contacts.types.day_of_week.DayOfWeek",
    "capo_ssm_contacts.types.coverage_times.CoverageTimes",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ShiftCoveragesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_ssm_contacts.types.coverage_times
        import capo_ssm_contacts.types.day_of_week

        out[capo_ssm_contacts.types.day_of_week._serialize_aws_json_1_1(key)] = (
            capo_ssm_contacts.types.coverage_times._serialize_aws_json_1_1(value)
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ShiftCoveragesMap:
    out: ShiftCoveragesMap = {}
    for key, value in data.items():
        import capo_ssm_contacts.types.day_of_week

        if value is None:
            continue
        import capo_ssm_contacts.types.coverage_times

        out[capo_ssm_contacts.types.day_of_week._deserialize_aws_json_1_1(key)] = (
            capo_ssm_contacts.types.coverage_times._deserialize_aws_json_1_1(value)
        )
    return out
