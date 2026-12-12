"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#QuicCidEncryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_arn
    import capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_reason_enum
    import capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_status_enum


class QuicCidEncryption(TypedDict, closed=True):
    secret_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_arn.QuicCidEncryptionSecretArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the secret that Elastic Load Balancing manages for you in Secrets Manager. Your targets read their encryption keys from this secret.</p>"""
    secret_status: NotRequired[
        "capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_status_enum.QuicCidEncryptionSecretStatusEnum"
    ]
    """<p>The status of the secret. The possible values are:</p> <ul> <li> <p> <code>active</code> – The secret is available for normal use and rotation.</p> </li> <li> <p> <code>impaired</code> – The load balancer can't rotate the secret. For the cause, see <code>Reason</code>.</p> </li> </ul>"""
    reason: NotRequired[
        "capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_reason_enum.QuicCidEncryptionSecretReasonEnum"
    ]
    """<p>The reason that the secret status is <code>impaired</code>. The possible values are:</p> <ul> <li> <p> <code>Secret.AccessDenied</code> – Your keys are still readable and your connections are unaffected, but the load balancer can't rotate the secret. Restore access to the secret for Elastic Load Balancing.</p> </li> <li> <p> <code>Secret.Deleted</code> – The secret no longer exists, so your targets can't read keys. If the secret is still in its recovery window, restore it and then set a rotation schedule in Secrets Manager. Otherwise, create a new target group.</p> </li> </ul> <p>After you correct the condition, the status stays <code>impaired</code> until the next rotation.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: QuicCidEncryption, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secret_arn" in value:
        pairs.append((f"{key_prefix}SecretArn", str(value["secret_arn"])))
    if "secret_status" in value:
        import capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_status_enum

        capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_status_enum.serialize_query(
            value["secret_status"], pairs, f"{key_prefix}SecretStatus"
        )
    if "reason" in value:
        import capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_reason_enum

        capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_reason_enum.serialize_query(
            value["reason"], pairs, f"{key_prefix}Reason"
        )


def deserialize_query(el: Element) -> QuicCidEncryption:
    out: QuicCidEncryption = {}  # type: ignore[typeddict-item]
    child_secret_arn = el.find("SecretArn")
    if child_secret_arn is not None:
        out["secret_arn"] = str(child_secret_arn.text or "")
    child_secret_status = el.find("SecretStatus")
    if child_secret_status is not None:
        import capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_status_enum

        out["secret_status"] = (
            capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_status_enum.deserialize_query(
                child_secret_status
            )
        )
    child_reason = el.find("Reason")
    if child_reason is not None:
        import capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_reason_enum

        out["reason"] = (
            capo_elastic_load_balancing_v2.types.quic_cid_encryption_secret_reason_enum.deserialize_query(
                child_reason
            )
        )
    return out
