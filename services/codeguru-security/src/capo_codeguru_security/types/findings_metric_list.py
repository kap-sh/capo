"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#FindingsMetricList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.account_findings_metric

FindingsMetricList: TypeAlias = list[
    "capo_codeguru_security.types.account_findings_metric.AccountFindingsMetric"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingsMetricList:
    import capo_codeguru_security.types.account_findings_metric

    out: FindingsMetricList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguru_security.types.account_findings_metric._deserialize_json(item)
        )
    return out
