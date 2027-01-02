"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleAction``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_mailmanager.errors import DeserializationError, SerializationError
from capo_mailmanager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mailmanager.types.add_header_action
    import capo_mailmanager.types.archive_action
    import capo_mailmanager.types.bounce_action
    import capo_mailmanager.types.deliver_to_mailbox_action
    import capo_mailmanager.types.deliver_to_q_business_action
    import capo_mailmanager.types.drop_action
    import capo_mailmanager.types.invoke_lambda_action
    import capo_mailmanager.types.relay_action
    import capo_mailmanager.types.replace_recipient_action
    import capo_mailmanager.types.reply_action
    import capo_mailmanager.types.s3_action
    import capo_mailmanager.types.send_action
    import capo_mailmanager.types.sns_action


class RuleActionDropMember(TypedDict, closed=True):
    Drop: "capo_mailmanager.types.drop_action.DropAction"


class RuleActionRelayMember(TypedDict, closed=True):
    Relay: "capo_mailmanager.types.relay_action.RelayAction"


class RuleActionArchiveMember(TypedDict, closed=True):
    Archive: "capo_mailmanager.types.archive_action.ArchiveAction"


class RuleActionWriteToS3Member(TypedDict, closed=True):
    WriteToS3: "capo_mailmanager.types.s3_action.S3Action"


class RuleActionSendMember(TypedDict, closed=True):
    Send: "capo_mailmanager.types.send_action.SendAction"


class RuleActionAddHeaderMember(TypedDict, closed=True):
    AddHeader: "capo_mailmanager.types.add_header_action.AddHeaderAction"


class RuleActionReplaceRecipientMember(TypedDict, closed=True):
    ReplaceRecipient: (
        "capo_mailmanager.types.replace_recipient_action.ReplaceRecipientAction"
    )


class RuleActionDeliverToMailboxMember(TypedDict, closed=True):
    DeliverToMailbox: (
        "capo_mailmanager.types.deliver_to_mailbox_action.DeliverToMailboxAction"
    )


class RuleActionDeliverToQBusinessMember(TypedDict, closed=True):
    DeliverToQBusiness: (
        "capo_mailmanager.types.deliver_to_q_business_action.DeliverToQBusinessAction"
    )


class RuleActionPublishToSnsMember(TypedDict, closed=True):
    PublishToSns: "capo_mailmanager.types.sns_action.SnsAction"


class RuleActionBounceMember(TypedDict, closed=True):
    Bounce: "capo_mailmanager.types.bounce_action.BounceAction"


class RuleActionInvokeLambdaMember(TypedDict, closed=True):
    InvokeLambda: "capo_mailmanager.types.invoke_lambda_action.InvokeLambdaAction"


class RuleActionReplyMember(TypedDict, closed=True):
    Reply: "capo_mailmanager.types.reply_action.ReplyAction"


RuleAction: TypeAlias = (
    RuleActionDropMember
    | RuleActionRelayMember
    | RuleActionArchiveMember
    | RuleActionWriteToS3Member
    | RuleActionSendMember
    | RuleActionAddHeaderMember
    | RuleActionReplaceRecipientMember
    | RuleActionDeliverToMailboxMember
    | RuleActionDeliverToQBusinessMember
    | RuleActionPublishToSnsMember
    | RuleActionBounceMember
    | RuleActionInvokeLambdaMember
    | RuleActionReplyMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RuleAction) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RuleAction: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Drop" in value:
        import capo_mailmanager.types.drop_action

        return {
            "Drop": capo_mailmanager.types.drop_action._serialize_aws_json_1_0(
                value["Drop"]
            )
        }
    elif "Relay" in value:
        import capo_mailmanager.types.relay_action

        return {
            "Relay": capo_mailmanager.types.relay_action._serialize_aws_json_1_0(
                value["Relay"]
            )
        }
    elif "Archive" in value:
        import capo_mailmanager.types.archive_action

        return {
            "Archive": capo_mailmanager.types.archive_action._serialize_aws_json_1_0(
                value["Archive"]
            )
        }
    elif "WriteToS3" in value:
        import capo_mailmanager.types.s3_action

        return {
            "WriteToS3": capo_mailmanager.types.s3_action._serialize_aws_json_1_0(
                value["WriteToS3"]
            )
        }
    elif "Send" in value:
        import capo_mailmanager.types.send_action

        return {
            "Send": capo_mailmanager.types.send_action._serialize_aws_json_1_0(
                value["Send"]
            )
        }
    elif "AddHeader" in value:
        import capo_mailmanager.types.add_header_action

        return {
            "AddHeader": capo_mailmanager.types.add_header_action._serialize_aws_json_1_0(
                value["AddHeader"]
            )
        }
    elif "ReplaceRecipient" in value:
        import capo_mailmanager.types.replace_recipient_action

        return {
            "ReplaceRecipient": capo_mailmanager.types.replace_recipient_action._serialize_aws_json_1_0(
                value["ReplaceRecipient"]
            )
        }
    elif "DeliverToMailbox" in value:
        import capo_mailmanager.types.deliver_to_mailbox_action

        return {
            "DeliverToMailbox": capo_mailmanager.types.deliver_to_mailbox_action._serialize_aws_json_1_0(
                value["DeliverToMailbox"]
            )
        }
    elif "DeliverToQBusiness" in value:
        import capo_mailmanager.types.deliver_to_q_business_action

        return {
            "DeliverToQBusiness": capo_mailmanager.types.deliver_to_q_business_action._serialize_aws_json_1_0(
                value["DeliverToQBusiness"]
            )
        }
    elif "PublishToSns" in value:
        import capo_mailmanager.types.sns_action

        return {
            "PublishToSns": capo_mailmanager.types.sns_action._serialize_aws_json_1_0(
                value["PublishToSns"]
            )
        }
    elif "Bounce" in value:
        import capo_mailmanager.types.bounce_action

        return {
            "Bounce": capo_mailmanager.types.bounce_action._serialize_aws_json_1_0(
                value["Bounce"]
            )
        }
    elif "InvokeLambda" in value:
        import capo_mailmanager.types.invoke_lambda_action

        return {
            "InvokeLambda": capo_mailmanager.types.invoke_lambda_action._serialize_aws_json_1_0(
                value["InvokeLambda"]
            )
        }
    elif "Reply" in value:
        import capo_mailmanager.types.reply_action

        return {
            "Reply": capo_mailmanager.types.reply_action._serialize_aws_json_1_0(
                value["Reply"]
            )
        }
    else:
        raise SerializationError("RuleAction: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> RuleAction:
    if data.get("Drop") is not None:
        import capo_mailmanager.types.drop_action

        return {
            "Drop": capo_mailmanager.types.drop_action._deserialize_aws_json_1_0(
                data["Drop"]
            )
        }
    elif data.get("Relay") is not None:
        import capo_mailmanager.types.relay_action

        return {
            "Relay": capo_mailmanager.types.relay_action._deserialize_aws_json_1_0(
                data["Relay"]
            )
        }
    elif data.get("Archive") is not None:
        import capo_mailmanager.types.archive_action

        return {
            "Archive": capo_mailmanager.types.archive_action._deserialize_aws_json_1_0(
                data["Archive"]
            )
        }
    elif data.get("WriteToS3") is not None:
        import capo_mailmanager.types.s3_action

        return {
            "WriteToS3": capo_mailmanager.types.s3_action._deserialize_aws_json_1_0(
                data["WriteToS3"]
            )
        }
    elif data.get("Send") is not None:
        import capo_mailmanager.types.send_action

        return {
            "Send": capo_mailmanager.types.send_action._deserialize_aws_json_1_0(
                data["Send"]
            )
        }
    elif data.get("AddHeader") is not None:
        import capo_mailmanager.types.add_header_action

        return {
            "AddHeader": capo_mailmanager.types.add_header_action._deserialize_aws_json_1_0(
                data["AddHeader"]
            )
        }
    elif data.get("ReplaceRecipient") is not None:
        import capo_mailmanager.types.replace_recipient_action

        return {
            "ReplaceRecipient": capo_mailmanager.types.replace_recipient_action._deserialize_aws_json_1_0(
                data["ReplaceRecipient"]
            )
        }
    elif data.get("DeliverToMailbox") is not None:
        import capo_mailmanager.types.deliver_to_mailbox_action

        return {
            "DeliverToMailbox": capo_mailmanager.types.deliver_to_mailbox_action._deserialize_aws_json_1_0(
                data["DeliverToMailbox"]
            )
        }
    elif data.get("DeliverToQBusiness") is not None:
        import capo_mailmanager.types.deliver_to_q_business_action

        return {
            "DeliverToQBusiness": capo_mailmanager.types.deliver_to_q_business_action._deserialize_aws_json_1_0(
                data["DeliverToQBusiness"]
            )
        }
    elif data.get("PublishToSns") is not None:
        import capo_mailmanager.types.sns_action

        return {
            "PublishToSns": capo_mailmanager.types.sns_action._deserialize_aws_json_1_0(
                data["PublishToSns"]
            )
        }
    elif data.get("Bounce") is not None:
        import capo_mailmanager.types.bounce_action

        return {
            "Bounce": capo_mailmanager.types.bounce_action._deserialize_aws_json_1_0(
                data["Bounce"]
            )
        }
    elif data.get("InvokeLambda") is not None:
        import capo_mailmanager.types.invoke_lambda_action

        return {
            "InvokeLambda": capo_mailmanager.types.invoke_lambda_action._deserialize_aws_json_1_0(
                data["InvokeLambda"]
            )
        }
    elif data.get("Reply") is not None:
        import capo_mailmanager.types.reply_action

        return {
            "Reply": capo_mailmanager.types.reply_action._deserialize_aws_json_1_0(
                data["Reply"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RuleAction: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleAction) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RuleAction: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Drop" in value:
        import capo_mailmanager.types.drop_action

        return {
            "Drop": capo_mailmanager.types.drop_action._serialize_cbor(value["Drop"])
        }
    elif "Relay" in value:
        import capo_mailmanager.types.relay_action

        return {
            "Relay": capo_mailmanager.types.relay_action._serialize_cbor(value["Relay"])
        }
    elif "Archive" in value:
        import capo_mailmanager.types.archive_action

        return {
            "Archive": capo_mailmanager.types.archive_action._serialize_cbor(
                value["Archive"]
            )
        }
    elif "WriteToS3" in value:
        import capo_mailmanager.types.s3_action

        return {
            "WriteToS3": capo_mailmanager.types.s3_action._serialize_cbor(
                value["WriteToS3"]
            )
        }
    elif "Send" in value:
        import capo_mailmanager.types.send_action

        return {
            "Send": capo_mailmanager.types.send_action._serialize_cbor(value["Send"])
        }
    elif "AddHeader" in value:
        import capo_mailmanager.types.add_header_action

        return {
            "AddHeader": capo_mailmanager.types.add_header_action._serialize_cbor(
                value["AddHeader"]
            )
        }
    elif "ReplaceRecipient" in value:
        import capo_mailmanager.types.replace_recipient_action

        return {
            "ReplaceRecipient": capo_mailmanager.types.replace_recipient_action._serialize_cbor(
                value["ReplaceRecipient"]
            )
        }
    elif "DeliverToMailbox" in value:
        import capo_mailmanager.types.deliver_to_mailbox_action

        return {
            "DeliverToMailbox": capo_mailmanager.types.deliver_to_mailbox_action._serialize_cbor(
                value["DeliverToMailbox"]
            )
        }
    elif "DeliverToQBusiness" in value:
        import capo_mailmanager.types.deliver_to_q_business_action

        return {
            "DeliverToQBusiness": capo_mailmanager.types.deliver_to_q_business_action._serialize_cbor(
                value["DeliverToQBusiness"]
            )
        }
    elif "PublishToSns" in value:
        import capo_mailmanager.types.sns_action

        return {
            "PublishToSns": capo_mailmanager.types.sns_action._serialize_cbor(
                value["PublishToSns"]
            )
        }
    elif "Bounce" in value:
        import capo_mailmanager.types.bounce_action

        return {
            "Bounce": capo_mailmanager.types.bounce_action._serialize_cbor(
                value["Bounce"]
            )
        }
    elif "InvokeLambda" in value:
        import capo_mailmanager.types.invoke_lambda_action

        return {
            "InvokeLambda": capo_mailmanager.types.invoke_lambda_action._serialize_cbor(
                value["InvokeLambda"]
            )
        }
    elif "Reply" in value:
        import capo_mailmanager.types.reply_action

        return {
            "Reply": capo_mailmanager.types.reply_action._serialize_cbor(value["Reply"])
        }
    else:
        raise SerializationError("RuleAction: no variant present")


def _deserialize_cbor(data: dict) -> RuleAction:
    if data.get("Drop") is not None:
        import capo_mailmanager.types.drop_action

        return {
            "Drop": capo_mailmanager.types.drop_action._deserialize_cbor(data["Drop"])
        }
    elif data.get("Relay") is not None:
        import capo_mailmanager.types.relay_action

        return {
            "Relay": capo_mailmanager.types.relay_action._deserialize_cbor(
                data["Relay"]
            )
        }
    elif data.get("Archive") is not None:
        import capo_mailmanager.types.archive_action

        return {
            "Archive": capo_mailmanager.types.archive_action._deserialize_cbor(
                data["Archive"]
            )
        }
    elif data.get("WriteToS3") is not None:
        import capo_mailmanager.types.s3_action

        return {
            "WriteToS3": capo_mailmanager.types.s3_action._deserialize_cbor(
                data["WriteToS3"]
            )
        }
    elif data.get("Send") is not None:
        import capo_mailmanager.types.send_action

        return {
            "Send": capo_mailmanager.types.send_action._deserialize_cbor(data["Send"])
        }
    elif data.get("AddHeader") is not None:
        import capo_mailmanager.types.add_header_action

        return {
            "AddHeader": capo_mailmanager.types.add_header_action._deserialize_cbor(
                data["AddHeader"]
            )
        }
    elif data.get("ReplaceRecipient") is not None:
        import capo_mailmanager.types.replace_recipient_action

        return {
            "ReplaceRecipient": capo_mailmanager.types.replace_recipient_action._deserialize_cbor(
                data["ReplaceRecipient"]
            )
        }
    elif data.get("DeliverToMailbox") is not None:
        import capo_mailmanager.types.deliver_to_mailbox_action

        return {
            "DeliverToMailbox": capo_mailmanager.types.deliver_to_mailbox_action._deserialize_cbor(
                data["DeliverToMailbox"]
            )
        }
    elif data.get("DeliverToQBusiness") is not None:
        import capo_mailmanager.types.deliver_to_q_business_action

        return {
            "DeliverToQBusiness": capo_mailmanager.types.deliver_to_q_business_action._deserialize_cbor(
                data["DeliverToQBusiness"]
            )
        }
    elif data.get("PublishToSns") is not None:
        import capo_mailmanager.types.sns_action

        return {
            "PublishToSns": capo_mailmanager.types.sns_action._deserialize_cbor(
                data["PublishToSns"]
            )
        }
    elif data.get("Bounce") is not None:
        import capo_mailmanager.types.bounce_action

        return {
            "Bounce": capo_mailmanager.types.bounce_action._deserialize_cbor(
                data["Bounce"]
            )
        }
    elif data.get("InvokeLambda") is not None:
        import capo_mailmanager.types.invoke_lambda_action

        return {
            "InvokeLambda": capo_mailmanager.types.invoke_lambda_action._deserialize_cbor(
                data["InvokeLambda"]
            )
        }
    elif data.get("Reply") is not None:
        import capo_mailmanager.types.reply_action

        return {
            "Reply": capo_mailmanager.types.reply_action._deserialize_cbor(
                data["Reply"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RuleAction: no recognized variant key")


def _redact_sensitive(value: RuleAction) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ReplaceRecipient" in value:
        import capo_mailmanager.types.replace_recipient_action

        out["ReplaceRecipient"] = (
            capo_mailmanager.types.replace_recipient_action._redact_sensitive(
                value["ReplaceRecipient"]
            )
        )
    if "Bounce" in value:
        import capo_mailmanager.types.bounce_action

        out["Bounce"] = capo_mailmanager.types.bounce_action._redact_sensitive(
            value["Bounce"]
        )
    if "Reply" in value:
        import capo_mailmanager.types.reply_action

        out["Reply"] = capo_mailmanager.types.reply_action._redact_sensitive(
            value["Reply"]
        )
    return out
