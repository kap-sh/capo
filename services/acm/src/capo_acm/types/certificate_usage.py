"""Generated from Smithy shape ``com.amazonaws.acm#CertificateUsage``."""

from typing import Literal, TypeAlias, cast

"""<p>The Extended Key Usage profile of an Amazon N2 certificate. Valid values:</p> <ul> <li> <p> <code>CLIENT_AND_SERVER_AUTH</code> – Authenticates both the client and the server.</p> </li> <li> <p> <code>CLIENT_AUTH_ONLY</code> – Authenticates only the client.</p> </li> </ul>"""
CertificateUsage: TypeAlias = Literal[
    "CLIENT_AND_SERVER_AUTH",
    "CLIENT_AUTH_ONLY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateUsage) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CertificateUsage:
    return cast(CertificateUsage, data)
