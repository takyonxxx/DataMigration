# SELECT column_name, data_type
# FROM information_schema.columns
# WHERE table_schema = 'iys' -- Replace 'your_schema_name' with the name of your schema
# AND table_name = 'via_transaction'; -- Replace 'your_table_name' with the name of your table

via_process = {
    [
        {
            "column_name": "types",
            "data_type": "character varying"
        },
        {
            "column_name": "user_ip",
            "data_type": "character varying"
        },
        {
            "column_name": "consent_pd",
            "data_type": "boolean"
        },
        {
            "column_name": "user_id",
            "data_type": "character varying"
        },
        {
            "column_name": "request_status",
            "data_type": "character varying"
        },
        {
            "column_name": "approving_user_ip",
            "data_type": "character varying"
        },
        {
            "column_name": "brand_codes",
            "data_type": "character varying"
        },
        {
            "column_name": "otp_code_retry_count",
            "data_type": "integer"
        },
        {
            "column_name": "request_id",
            "data_type": "character varying"
        },
        {
            "column_name": "id",
            "data_type": "integer"
        },
        {
            "column_name": "last_update_date",
            "data_type": "timestamp without time zone"
        },
        {
            "column_name": "base_doc_id",
            "data_type": "character varying"
        },
        {
            "column_name": "consent_cm",
            "data_type": "boolean"
        },
        {
            "column_name": "creation_date",
            "data_type": "timestamp without time zone"
        },
        {
            "column_name": "recipient_name",
            "data_type": "character varying"
        },
        {
            "column_name": "title",
            "data_type": "character varying"
        },
        {
            "column_name": "short_url",
            "data_type": "character varying"
        },
        {
            "column_name": "source",
            "data_type": "character varying"
        },
        {
            "column_name": "user_type",
            "data_type": "character varying"
        },
        {
            "column_name": "otp_id",
            "data_type": "character varying"
        },
        {
            "column_name": "verification_type",
            "data_type": "character varying"
        },
        {
            "column_name": "is_mail",
            "data_type": "boolean"
        },
        {
            "column_name": "base_doc_link",
            "data_type": "character varying"
        },
        {
            "column_name": "via_credit_used",
            "data_type": "integer"
        },
        {
            "column_name": "is_call",
            "data_type": "boolean"
        },
        {
            "column_name": "is_msg",
            "data_type": "boolean"
        },
        {
            "column_name": "recipient",
            "data_type": "character varying"
        },
        {
            "column_name": "otp_code_request_time",
            "data_type": "timestamp without time zone"
        },
        {
            "column_name": "recipient_type",
            "data_type": "character varying"
        },
        {
            "column_name": "iys_code",
            "data_type": "integer"
        },
        {
            "column_name": "recipient_id_number",
            "data_type": "character varying"
        },
        {
            "column_name": "service_provider_short_name",
            "data_type": "character varying"
        },
        {
            "column_name": "approval_url",
            "data_type": "character varying"
        },
        {
            "column_name": "response_otp_code",
            "data_type": "character varying"
        },
        {
            "column_name": "username",
            "data_type": "character varying"
        }
    ]}

via_process_detail = {
    [
        {
            "column_name": "recipient_id_number",
            "data_type": "character varying"
        },
        {
            "column_name": "operation_type",
            "data_type": "character varying"
        },
        {
            "column_name": "consent_date",
            "data_type": "timestamp without time zone"
        },
        {
            "column_name": "transaction_id",
            "data_type": "character varying"
        },
        {
            "column_name": "id",
            "data_type": "integer"
        },
        {
            "column_name": "via_process_id",
            "data_type": "integer"
        },
        {
            "column_name": "iys_code",
            "data_type": "integer"
        },
        {
            "column_name": "operation_status",
            "data_type": "character varying"
        },
        {
            "column_name": "recipient",
            "data_type": "character varying"
        },
        {
            "column_name": "title",
            "data_type": "character varying"
        },
        {
            "column_name": "operation_date",
            "data_type": "timestamp without time zone"
        },
        {
            "column_name": "type",
            "data_type": "character varying"
        },
        {
            "column_name": "recipient_name",
            "data_type": "character varying"
        },
        {
            "column_name": "source",
            "data_type": "character varying"
        },
        {
            "column_name": "via_transaction_id",
            "data_type": "integer"
        },
        {
            "column_name": "brand_code",
            "data_type": "character varying"
        },
        {
            "column_name": "recipient_type",
            "data_type": "character varying"
        },
        {
            "column_name": "via_subscription_id",
            "data_type": "integer"
        }
    ]}

via_transaction = {
    [
        {
            "column_name": "via_process_request_id",
            "data_type": "character varying"
        },
        {
            "column_name": "title",
            "data_type": "character varying"
        },
        {
            "column_name": "username",
            "data_type": "character varying"
        },
        {
            "column_name": "user_id",
            "data_type": "character varying"
        },
        {
            "column_name": "brand_codes",
            "data_type": "character varying"
        },
        {
            "column_name": "user_type",
            "data_type": "character varying"
        },
        {
            "column_name": "id",
            "data_type": "integer"
        },
        {
            "column_name": "iys_code",
            "data_type": "integer"
        },
        {
            "column_name": "transaction_type",
            "data_type": "integer"
        },
        {
            "column_name": "transaction_date",
            "data_type": "timestamp without time zone"
        },
        {
            "column_name": "current_via_credit",
            "data_type": "integer"
        },
        {
            "column_name": "iys_via_subscription_id",
            "data_type": "character varying"
        },
        {
            "column_name": "transaction_detail_type",
            "data_type": "character varying"
        },
        {
            "column_name": "transaction_amount",
            "data_type": "integer"
        }
    ]}
