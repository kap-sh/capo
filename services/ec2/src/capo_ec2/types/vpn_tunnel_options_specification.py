"""Generated from Smithy shape ``com.amazonaws.ec2#VpnTunnelOptionsSpecification``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.additional_key_exchanges_request_specification
    import capo_ec2.types.boolean
    import capo_ec2.types.ike_versions_request_list
    import capo_ec2.types.integer
    import capo_ec2.types.phase1_dh_group_numbers_request_list
    import capo_ec2.types.phase1_encryption_algorithms_request_list
    import capo_ec2.types.phase1_integrity_algorithms_request_list
    import capo_ec2.types.phase2_dh_group_numbers_request_list
    import capo_ec2.types.phase2_encryption_algorithms_request_list
    import capo_ec2.types.phase2_integrity_algorithms_request_list
    import capo_ec2.types.pre_shared_key
    import capo_ec2.types.string
    import capo_ec2.types.vpn_tunnel_log_options_specification


class VpnTunnelOptionsSpecification(TypedDict, closed=True):
    tunnel_inside_cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The range of inside IPv4 addresses for the tunnel. Any specified CIDR blocks must be unique across all VPN connections that use the same virtual private gateway. </p> <p>Constraints: A size /30 CIDR block from the <code>169.254.0.0/16</code> range. The following CIDR blocks are reserved and cannot be used:</p> <ul> <li> <p> <code>169.254.0.0/30</code> </p> </li> <li> <p> <code>169.254.1.0/30</code> </p> </li> <li> <p> <code>169.254.2.0/30</code> </p> </li> <li> <p> <code>169.254.3.0/30</code> </p> </li> <li> <p> <code>169.254.4.0/30</code> </p> </li> <li> <p> <code>169.254.5.0/30</code> </p> </li> <li> <p> <code>169.254.169.252/30</code> </p> </li> </ul>"""
    tunnel_inside_ipv6_cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The range of inside IPv6 addresses for the tunnel. Any specified CIDR blocks must be unique across all VPN connections that use the same transit gateway.</p> <p>Constraints: A size /126 CIDR block from the local <code>fd00::/8</code> range.</p>"""
    pre_shared_key: NotRequired["capo_ec2.types.pre_shared_key.preSharedKey"]
    """<p>The pre-shared key (PSK) to establish initial authentication between the virtual private gateway and customer gateway.</p> <p>Constraints: Allowed characters are alphanumeric characters, periods (.), and underscores (_). Must be between 8 and 64 characters in length and cannot start with zero (0).</p>"""
    phase1_lifetime_seconds: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The lifetime for phase 1 of the IKE negotiation, in seconds.</p> <p>Constraints: A value between 900 and 28,800.</p> <p>Default: <code>28800</code> </p>"""
    phase2_lifetime_seconds: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The lifetime for phase 2 of the IKE negotiation, in seconds.</p> <p>Constraints: A value between 900 and 3,600. The value must be less than the value for <code>Phase1LifetimeSeconds</code>.</p> <p>Default: <code>3600</code> </p>"""
    rekey_margin_time_seconds: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The margin time, in seconds, before the phase 2 lifetime expires, during which the Amazon Web Services side of the VPN connection performs an IKE rekey. The exact time of the rekey is randomly selected based on the value for <code>RekeyFuzzPercentage</code>.</p> <p>Constraints: A value between 60 and half of <code>Phase2LifetimeSeconds</code>.</p> <p>Default: <code>270</code> </p>"""
    rekey_fuzz_percentage: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The percentage of the rekey window (determined by <code>RekeyMarginTimeSeconds</code>) during which the rekey time is randomly selected.</p> <p>Constraints: A value between 0 and 100.</p> <p>Default: <code>100</code> </p>"""
    replay_window_size: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of packets in an IKE replay window.</p> <p>Constraints: A value between 64 and 2048.</p> <p>Default: <code>1024</code> </p>"""
    dpd_timeout_seconds: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of seconds after which a DPD timeout occurs.</p> <p>Constraints: A value greater than or equal to 30.</p> <p>Default: <code>40</code> </p>"""
    dpd_timeout_action: NotRequired["capo_ec2.types.string.String"]
    """<p>The action to take after DPD timeout occurs. Specify <code>restart</code> to restart the IKE initiation. Specify <code>clear</code> to end the IKE session.</p> <p>Valid Values: <code>clear</code> | <code>none</code> | <code>restart</code> </p> <p>Default: <code>clear</code> </p>"""
    phase1_encryption_algorithms: NotRequired[
        "capo_ec2.types.phase1_encryption_algorithms_request_list.Phase1EncryptionAlgorithmsRequestList"
    ]
    """<p>One or more encryption algorithms that are permitted for the VPN tunnel for phase 1 IKE negotiations.</p> <p>Valid values: <code>AES128</code> | <code>AES256</code> | <code>AES128-GCM-16</code> | <code>AES256-GCM-16</code> </p>"""
    phase2_encryption_algorithms: NotRequired[
        "capo_ec2.types.phase2_encryption_algorithms_request_list.Phase2EncryptionAlgorithmsRequestList"
    ]
    """<p>One or more encryption algorithms that are permitted for the VPN tunnel for phase 2 IKE negotiations.</p> <p>Valid values: <code>AES128</code> | <code>AES256</code> | <code>AES128-GCM-16</code> | <code>AES256-GCM-16</code> </p>"""
    phase1_integrity_algorithms: NotRequired[
        "capo_ec2.types.phase1_integrity_algorithms_request_list.Phase1IntegrityAlgorithmsRequestList"
    ]
    """<p>One or more integrity algorithms that are permitted for the VPN tunnel for phase 1 IKE negotiations.</p> <p>Valid values: <code>SHA1</code> | <code>SHA2-256</code> | <code>SHA2-384</code> | <code>SHA2-512</code> </p>"""
    phase2_integrity_algorithms: NotRequired[
        "capo_ec2.types.phase2_integrity_algorithms_request_list.Phase2IntegrityAlgorithmsRequestList"
    ]
    """<p>One or more integrity algorithms that are permitted for the VPN tunnel for phase 2 IKE negotiations.</p> <p>Valid values: <code>SHA1</code> | <code>SHA2-256</code> | <code>SHA2-384</code> | <code>SHA2-512</code> </p>"""
    phase1_dh_group_numbers: NotRequired[
        "capo_ec2.types.phase1_dh_group_numbers_request_list.Phase1DHGroupNumbersRequestList"
    ]
    """<p>One or more Diffie-Hellman group numbers that are permitted for the VPN tunnel for phase 1 IKE negotiations.</p> <p>Valid values: <code>2</code> | <code>14</code> | <code>15</code> | <code>16</code> | <code>17</code> | <code>18</code> | <code>19</code> | <code>20</code> | <code>21</code> | <code>22</code> | <code>23</code> | <code>24</code> | <code>35</code> </p>"""
    phase2_dh_group_numbers: NotRequired[
        "capo_ec2.types.phase2_dh_group_numbers_request_list.Phase2DHGroupNumbersRequestList"
    ]
    """<p>One or more Diffie-Hellman group numbers that are permitted for the VPN tunnel for phase 2 IKE negotiations.</p> <p>Valid values: <code>2</code> | <code>5</code> | <code>14</code> | <code>15</code> | <code>16</code> | <code>17</code> | <code>18</code> | <code>19</code> | <code>20</code> | <code>21</code> | <code>22</code> | <code>23</code> | <code>24</code> | <code>35</code> | <code>36</code> | <code>37</code> </p>"""
    ike_versions: NotRequired[
        "capo_ec2.types.ike_versions_request_list.IKEVersionsRequestList"
    ]
    """<p>The IKE versions that are permitted for the VPN tunnel.</p> <p>Valid values: <code>ikev1</code> | <code>ikev2</code> </p>"""
    startup_action: NotRequired["capo_ec2.types.string.String"]
    """<p>The action to take when the establishing the tunnel for the VPN connection. By default, your customer gateway device must initiate the IKE negotiation and bring up the tunnel. Specify <code>start</code> for Amazon Web Services to initiate the IKE negotiation.</p> <p>Valid Values: <code>add</code> | <code>start</code> </p> <p>Default: <code>add</code> </p>"""
    log_options: NotRequired[
        "capo_ec2.types.vpn_tunnel_log_options_specification.VpnTunnelLogOptionsSpecification"
    ]
    """<p>Options for logging VPN tunnel activity.</p>"""
    enable_tunnel_lifecycle_control: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Turn on or off tunnel endpoint lifecycle control feature.</p>"""
    phase1_additional_key_exchanges: NotRequired[
        "capo_ec2.types.additional_key_exchanges_request_specification.AdditionalKeyExchangesRequestSpecification"
    ]
    """<p>One or more additional key exchange rounds that are permitted for the VPN tunnel for phase 1 IKE negotiations. Additional key exchanges occur after the initial Diffie-Hellman exchange. Each round must have a unique round number.</p> <p>Additional key exchanges are supported only with IKEv2. You can't specify a <code>required</code> round if <code>IKEVersions</code> contains only <code>ikev1</code>.</p>"""
    phase2_additional_key_exchanges: NotRequired[
        "capo_ec2.types.additional_key_exchanges_request_specification.AdditionalKeyExchangesRequestSpecification"
    ]
    """<p>One or more additional key exchange rounds that are permitted for the VPN tunnel for phase 2 IKE negotiations. Additional key exchanges occur after the initial Diffie-Hellman exchange. Each round must have a unique round number.</p> <p>Additional key exchanges are supported only with IKEv2. You can't specify a <code>required</code> round if <code>IKEVersions</code> contains only <code>ikev1</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VpnTunnelOptionsSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "tunnel_inside_cidr" in value:
        pairs.append(
            (f"{key_prefix}TunnelInsideCidr", str(value["tunnel_inside_cidr"]))
        )
    if "tunnel_inside_ipv6_cidr" in value:
        pairs.append(
            (f"{key_prefix}TunnelInsideIpv6Cidr", str(value["tunnel_inside_ipv6_cidr"]))
        )
    if "pre_shared_key" in value:
        pairs.append((f"{key_prefix}PreSharedKey", str(value["pre_shared_key"])))
    if "phase1_lifetime_seconds" in value:
        pairs.append(
            (
                f"{key_prefix}Phase1LifetimeSeconds",
                str(value["phase1_lifetime_seconds"]),
            )
        )
    if "phase2_lifetime_seconds" in value:
        pairs.append(
            (
                f"{key_prefix}Phase2LifetimeSeconds",
                str(value["phase2_lifetime_seconds"]),
            )
        )
    if "rekey_margin_time_seconds" in value:
        pairs.append(
            (
                f"{key_prefix}RekeyMarginTimeSeconds",
                str(value["rekey_margin_time_seconds"]),
            )
        )
    if "rekey_fuzz_percentage" in value:
        pairs.append(
            (f"{key_prefix}RekeyFuzzPercentage", str(value["rekey_fuzz_percentage"]))
        )
    if "replay_window_size" in value:
        pairs.append(
            (f"{key_prefix}ReplayWindowSize", str(value["replay_window_size"]))
        )
    if "dpd_timeout_seconds" in value:
        pairs.append(
            (f"{key_prefix}DPDTimeoutSeconds", str(value["dpd_timeout_seconds"]))
        )
    if "dpd_timeout_action" in value:
        pairs.append(
            (f"{key_prefix}DPDTimeoutAction", str(value["dpd_timeout_action"]))
        )
    if "phase1_encryption_algorithms" in value:
        import capo_ec2.types.phase1_encryption_algorithms_request_list

        capo_ec2.types.phase1_encryption_algorithms_request_list._serialize_ec2_query(
            value["phase1_encryption_algorithms"],
            pairs,
            f"{key_prefix}Phase1EncryptionAlgorithm",
        )
    if "phase2_encryption_algorithms" in value:
        import capo_ec2.types.phase2_encryption_algorithms_request_list

        capo_ec2.types.phase2_encryption_algorithms_request_list._serialize_ec2_query(
            value["phase2_encryption_algorithms"],
            pairs,
            f"{key_prefix}Phase2EncryptionAlgorithm",
        )
    if "phase1_integrity_algorithms" in value:
        import capo_ec2.types.phase1_integrity_algorithms_request_list

        capo_ec2.types.phase1_integrity_algorithms_request_list._serialize_ec2_query(
            value["phase1_integrity_algorithms"],
            pairs,
            f"{key_prefix}Phase1IntegrityAlgorithm",
        )
    if "phase2_integrity_algorithms" in value:
        import capo_ec2.types.phase2_integrity_algorithms_request_list

        capo_ec2.types.phase2_integrity_algorithms_request_list._serialize_ec2_query(
            value["phase2_integrity_algorithms"],
            pairs,
            f"{key_prefix}Phase2IntegrityAlgorithm",
        )
    if "phase1_dh_group_numbers" in value:
        import capo_ec2.types.phase1_dh_group_numbers_request_list

        capo_ec2.types.phase1_dh_group_numbers_request_list._serialize_ec2_query(
            value["phase1_dh_group_numbers"], pairs, f"{key_prefix}Phase1DHGroupNumber"
        )
    if "phase2_dh_group_numbers" in value:
        import capo_ec2.types.phase2_dh_group_numbers_request_list

        capo_ec2.types.phase2_dh_group_numbers_request_list._serialize_ec2_query(
            value["phase2_dh_group_numbers"], pairs, f"{key_prefix}Phase2DHGroupNumber"
        )
    if "ike_versions" in value:
        import capo_ec2.types.ike_versions_request_list

        capo_ec2.types.ike_versions_request_list._serialize_ec2_query(
            value["ike_versions"], pairs, f"{key_prefix}IKEVersion"
        )
    if "startup_action" in value:
        pairs.append((f"{key_prefix}StartupAction", str(value["startup_action"])))
    if "log_options" in value:
        import capo_ec2.types.vpn_tunnel_log_options_specification

        capo_ec2.types.vpn_tunnel_log_options_specification._serialize_ec2_query(
            value["log_options"], pairs, f"{key_prefix}LogOptions"
        )
    if "enable_tunnel_lifecycle_control" in value:
        pairs.append(
            (
                f"{key_prefix}EnableTunnelLifecycleControl",
                "true" if value["enable_tunnel_lifecycle_control"] else "false",
            )
        )
    if "phase1_additional_key_exchanges" in value:
        import capo_ec2.types.additional_key_exchanges_request_specification

        capo_ec2.types.additional_key_exchanges_request_specification._serialize_ec2_query(
            value["phase1_additional_key_exchanges"],
            pairs,
            f"{key_prefix}Phase1AdditionalKeyExchange",
        )
    if "phase2_additional_key_exchanges" in value:
        import capo_ec2.types.additional_key_exchanges_request_specification

        capo_ec2.types.additional_key_exchanges_request_specification._serialize_ec2_query(
            value["phase2_additional_key_exchanges"],
            pairs,
            f"{key_prefix}Phase2AdditionalKeyExchange",
        )


def _redact_sensitive(value: VpnTunnelOptionsSpecification) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "pre_shared_key" in value:
        out["pre_shared_key"] = "*** Sensitive Data Redacted ***"
    return out
