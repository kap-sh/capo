"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ClientCertificateIdentityFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_action
    import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_field
    import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_match_type
    import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_value


class ClientCertificateIdentityFilter(TypedDict, closed=True):
    field: NotRequired[
        "capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_field.ClientCertificateIdentityFilterField"
    ]
    """<p>The client certificate field to match. The possible values are:</p> <ul> <li> <p> <code>subject-cn</code> – The common name in the certificate subject.</p> </li> <li> <p> <code>subject-ou</code> – The organizational unit in the certificate subject.</p> </li> <li> <p> <code>san-dns</code> – A DNS name in the subject alternative name (SAN).</p> </li> <li> <p> <code>san-uri</code> – A URI in the subject alternative name (SAN).</p> </li> </ul> <p>If the client certificate doesn't contain the field, the filter doesn't match. If the field has multiple values, the filter matches if it matches any one of the values.</p>"""
    action: NotRequired[
        "capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_action.ClientCertificateIdentityFilterAction"
    ]
    """<p>The action to take when the client certificate matches the filter. The only supported action is <code>accept</code>.</p>"""
    match_type: NotRequired[
        "capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_match_type.ClientCertificateIdentityFilterMatchType"
    ]
    """<p>The match type. The possible values are <code>exact</code> and <code>prefix</code>.</p> <p>For the <code>subject-cn</code>, <code>subject-ou</code>, and <code>san-dns</code> fields, matching is case-insensitive. For the <code>san-uri</code> field, the scheme and host are matched case-insensitively, and the rest of the URI is matched case-sensitively.</p>"""
    value: NotRequired[
        "capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_value.ClientCertificateIdentityFilterValue"
    ]
    """<p>The value to match. The value must be 1–256 printable ASCII characters.</p> <p>If the field is <code>san-uri</code>, the value must begin with a letter. Before the first colon, the value can contain only letters, digits, plus signs (+), hyphens (-), or periods (.). If the match type is <code>exact</code>, the value must contain a colon. For example, <code>spiffe://example.com/workload</code> is a valid value.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ClientCertificateIdentityFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "field" in value:
        import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_field

        capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_field._serialize_query(
            value["field"], pairs, f"{key_prefix}Field"
        )
    if "action" in value:
        import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_action

        capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_action._serialize_query(
            value["action"], pairs, f"{key_prefix}Action"
        )
    if "match_type" in value:
        import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_match_type

        capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_match_type._serialize_query(
            value["match_type"], pairs, f"{key_prefix}MatchType"
        )
    if "value" in value:
        pairs.append((f"{key_prefix}Value", str(value["value"])))


def _deserialize_query(el: Element) -> ClientCertificateIdentityFilter:
    out: ClientCertificateIdentityFilter = {}  # type: ignore[typeddict-item]
    child_field = el.find("Field")
    if child_field is not None:
        import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_field

        out["field"] = (
            capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_field._deserialize_query(
                child_field
            )
        )
    child_action = el.find("Action")
    if child_action is not None:
        import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_action

        out["action"] = (
            capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_action._deserialize_query(
                child_action
            )
        )
    child_match_type = el.find("MatchType")
    if child_match_type is not None:
        import capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_match_type

        out["match_type"] = (
            capo_elastic_load_balancing_v2.types.client_certificate_identity_filter_match_type._deserialize_query(
                child_match_type
            )
        )
    child_value = el.find("Value")
    if child_value is not None:
        out["value"] = str(child_value.text or "")
    return out
