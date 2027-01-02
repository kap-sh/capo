"""Generated from Smithy shape ``com.amazonaws.kafka#ClientAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.sasl
    import capo_kafka.types.tls
    import capo_kafka.types.unauthenticated


class ClientAuthentication(TypedDict, closed=True):
    sasl: NotRequired["capo_kafka.types.sasl.Sasl"]
    """<p>Details for ClientAuthentication using SASL.</p>"""
    tls: NotRequired["capo_kafka.types.tls.Tls"]
    """<p>Details for ClientAuthentication using TLS.</p>"""
    unauthenticated: NotRequired["capo_kafka.types.unauthenticated.Unauthenticated"]
    """<p>Contains information about unauthenticated traffic to the cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClientAuthentication) -> dict:
    out: dict = {}
    if "sasl" in value:
        import capo_kafka.types.sasl

        out["sasl"] = capo_kafka.types.sasl._serialize_json(value["sasl"])
    if "tls" in value:
        import capo_kafka.types.tls

        out["tls"] = capo_kafka.types.tls._serialize_json(value["tls"])
    if "unauthenticated" in value:
        import capo_kafka.types.unauthenticated

        out["unauthenticated"] = capo_kafka.types.unauthenticated._serialize_json(
            value["unauthenticated"]
        )
    return out


def _deserialize_json(data: dict) -> ClientAuthentication:
    out: ClientAuthentication = {}  # type: ignore[typeddict-item]
    if data.get("sasl") is not None:
        import capo_kafka.types.sasl

        out["sasl"] = capo_kafka.types.sasl._deserialize_json(data["sasl"])
    if data.get("tls") is not None:
        import capo_kafka.types.tls

        out["tls"] = capo_kafka.types.tls._deserialize_json(data["tls"])
    if data.get("unauthenticated") is not None:
        import capo_kafka.types.unauthenticated

        out["unauthenticated"] = capo_kafka.types.unauthenticated._deserialize_json(
            data["unauthenticated"]
        )
    return out
