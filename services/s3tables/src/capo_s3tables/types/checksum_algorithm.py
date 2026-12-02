"""Generated from Smithy shape ``com.amazonaws.s3tables#ChecksumAlgorithm``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies the algorithm to use to calculate the checksum of a <code>PutRows</code> payload. The following values are possible:</p> <ul> <li> <p> <code>CRC32</code> </p> </li> <li> <p> <code>CRC32C</code> </p> </li> <li> <p> <code>CRC64NVME</code> </p> </li> <li> <p> <code>SHA1</code> </p> </li> <li> <p> <code>SHA256</code> </p> </li> </ul>"""
ChecksumAlgorithm: TypeAlias = Literal[
    "CRC32",
    "CRC32C",
    "CRC64NVME",
    "SHA1",
    "SHA256",
]


# --- restJson1 ser/de ---
def serialize_json(value: ChecksumAlgorithm) -> str:
    return value


def deserialize_json(data: str) -> ChecksumAlgorithm:
    return cast(ChecksumAlgorithm, data)
