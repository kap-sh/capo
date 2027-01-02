"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TargetHealthReasonEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

TargetHealthReasonEnum: TypeAlias = Literal[
    "Elb.RegistrationInProgress",
    "Elb.InitialHealthChecking",
    "Target.ResponseCodeMismatch",
    "Target.Timeout",
    "Target.FailedHealthChecks",
    "Target.NotRegistered",
    "Target.NotInUse",
    "Target.DeregistrationInProgress",
    "Target.InvalidState",
    "Target.IpUnusable",
    "Target.HealthCheckDisabled",
    "Elb.InternalError",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> TargetHealthReasonEnum:
    return cast(TargetHealthReasonEnum, text)


def _deserialize_query(el: Element) -> TargetHealthReasonEnum:
    return _from_query_text(el.text or "")
