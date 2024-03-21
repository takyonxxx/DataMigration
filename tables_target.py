tbl_request = {
    [
        {
            "column_name": "id",
            "data_type": "bigint"
        },
        {
            "column_name": "request_date",
            "data_type": "timestamp with time zone"
        },
        {
            "column_name": "user_id",
            "data_type": "character varying"
        },
        {
            "column_name": "iys_code",
            "data_type": "character varying"
        },
        {
            "column_name": "recipient",
            "data_type": "character varying"
        },
        {
            "column_name": "recipient_type",
            "data_type": "character varying"
        },
        {
            "column_name": "recipient_name",
            "data_type": "character varying"
        },
        {
            "column_name": "recipient_id_number",
            "data_type": "character varying"
        },
        {
            "column_name": "source_id",
            "data_type": "bigint"
        },
        {
            "column_name": "request_id",
            "data_type": "character varying"
        },
        {
            "column_name": "form_id",
            "data_type": "character varying"
        },
        {
            "column_name": "source",
            "data_type": "character varying"
        },
        {
            "column_name": "username",
            "data_type": "character varying"
        }
    ]}

tbl_request_detail = {
    [
        {
            "column_name": "id",
            "data_type": "bigint"
        },
        {
            "column_name": "request_id",
            "data_type": "bigint"
        },
        {
            "column_name": "brand_code",
            "data_type": "character varying"
        },
        {
            "column_name": "operation_status",
            "data_type": "boolean"
        },
        {
            "column_name": "type_id",
            "data_type": "bigint"
        },
        {
            "column_name": "creation_date",
            "data_type": "timestamp with time zone"
        },
        {
            "column_name": "updated_date",
            "data_type": "timestamp with time zone"
        },
        {
            "column_name": "properties",
            "data_type": "jsonb"
        }
    ]}

tbl_transaction = {
    [
        {
            "column_name": "id",
            "data_type": "integer"
        },
        {
            "column_name": "current_via_credit",
            "data_type": "integer"
        },
        {
            "column_name": "iys_code",
            "data_type": "character varying"
        },
        {
            "column_name": "transaction_amount",
            "data_type": "integer"
        },
        {
            "column_name": "transaction_date",
            "data_type": "timestamp with time zone"
        },
        {
            "column_name": "transaction_type",
            "data_type": "character varying"
        },
        {
            "column_name": "request_id",
            "data_type": "bigint"
        },
        {
            "column_name": "iys_via_subscription_id",
            "data_type": "character varying"
        }
    ]}
