"""Generated from Smithy shape ``com.amazonaws.pcs#DeepHealthCheckOnStartProfile``."""

from typing import Literal, TypeAlias, cast

"""<p>The deep health check profile to run each time an instance starts. Each profile other than <code>NONE</code> runs NVIDIA Data Center GPU Manager (DCGM) diagnostics. More thorough profiles run more tests and add more time to instance launch. Valid values:</p> <ul> <li> <p> <code>NONE</code> – Turns off the deep health check. You can't specify <code>repairAction</code> with this profile.</p> </li> <li> <p> <code>QUICK</code> – Runs basic GPU tests (DCGM diagnostics level 1). This profile adds the least time to instance launch.</p> </li> <li> <p> <code>MEDIUM</code> – Runs extended GPU tests (DCGM diagnostics level 2).</p> </li> <li> <p> <code>LONG</code> – Runs GPU stress and diagnostic tests (DCGM diagnostics level 3). This profile adds the most time to instance launch.</p> </li> </ul>"""
DeepHealthCheckOnStartProfile: TypeAlias = Literal[
    "NONE",
    "QUICK",
    "MEDIUM",
    "LONG",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeepHealthCheckOnStartProfile) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> DeepHealthCheckOnStartProfile:
    return cast(DeepHealthCheckOnStartProfile, data)
