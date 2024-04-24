# Define a mapping from source tables to target tables

migration_map = {
    "via_process": "tbl_request",
    "via_process_detail": "tbl_request_detail",
    "via_transaction": "tbl_transaction",
    # "base_document": "idler form_idye dönüşecek",
    # "brand_keywords": "taşınmayacak",
    # "registration": "taşınmayacak.",
    # "subscription": "taşınmayacak.",
    # "subscription_package": "taşınmayacak.",
    # "via_report": "taşınmayacak.",
    # "via_subscription": "taşınmayacak.",
    # "via_subscription_package": "taşınmayacak.",
    # "consent_hash_link": "via - core'da tablo oluşturulacak ve daha sonra taşınacak",
    # "consent_hash_link_request_ids": "via - core'da tablo oluşturulacak ve daha sonra taşınacak.",
    # "message": "via - core'da tablo oluşturulacak ve daha sonra taşınacak.",
    # "notification_template_for_via": "iys - coreda via için kullanılıyor daha sonra taşınacak.",
    # "via_signed_document": "via - core'da tablo oluşturulacak ve daha sonra taşınacak",
}
via_process_map = {
    'id': 'id',
    'creation_date': 'request_date',
    'user_id': 'user_id',
    'iys_code': 'iys_code',
    'recipient': 'recipient',
    'recipient_type': 'recipient_type',
    'recipient_name': 'recipient_name',
    'recipient_id_number': 'recipient_id_number',
    'verification_type': 'source_id',  # tb_concent_sources
    'request_id': 'request_id',
    'form_id': 'form_id',  # her base_doc_id için bir form id oluşturulacak
    'source': 'source',
    'username': 'username',
}

via_process_detail_map = {
    'id': 'id',
    'via_process_id': 'request_id',
    'brand_code': 'brand_code',
    'operation_status': 'operation_status',  # No_opertaıon onay
    'type': 'type_id',  # tbl_consent_type_choices, type_name
    'operation_date': 'created_date',  # Renamed key for created_date
    'properties': 'properties',  # otp_id, response_otp_code
    'title': 'title',
    'user_id': 'userId',
    'user_ip': 'userIp',
    'short_url': 'shortUrl',
    'user_type': 'userType',
    'recipient': 'recipient',
    'request_id': 'requestId',
    'brand_codes': 'brandCodes',
    'base_doc_link': 'documentLink',
    'base_doc_id': 'documentId',
    'approval_url': 'approvalUrl',
    'approving_user_ip': 'approvingIp',
    'consent_date': 'consentDate',
    'otp_code_retry_count': 'otpRetryCount',
    'otp_code_request_time': 'otpCodeRequestTime',
    'recipient_name': 'recipientName',
    'recipient_type': 'recipientType',
    'service_provider_short_name': 'serviceProviderShortName',
    'otp_id': 'otp_id',
    'response_otp_code': 'response_otp_code',
}

via_transaction_map = {
    'id': 'id',
    'current_via_credit': 'current_via_credit',
    'iys_code': 'iys_code',
    'transaction_amount': 'transaction_amount',
    'transaction_date': 'transaction_date',
    'transaction_type': 'transaction_type',  # 0 -> TOP_UP, 1 -> EXPENDITURE
    'via_process_request_id': 'request_id',
    'iys_via_subscription_id': 'iys_via_subscription_id'
}

base_document_map = {
    'base_doc_link': 'base_doc_link',
    'base_doc_id': 'base_doc_id',
    'iys_code': 'iys_code',
    'creation_date': 'creation_date',
    'last_update_date': 'last_update_date'
}
#
# via_process_detailden via_process e gidip request_status al
# tbl_request_history
via_process_request_status_map = {
    "CLARIFICATION_SENT": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SUCCESS",
        "tbl_stage": "COMPLETED"
    },
    "OTP_CODE_SENT": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SUCCESS",
        "tbl_stage": "COMPLETED"
    },
    "OTP_CONFIRMED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SYSTEM_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "OTP_TIMEOUT": {
        "tbl_request_detail_id": 1,
        "tbl_status": "OTP_CODE_EXPIRED",
        "tbl_stage": "COMPLETED"
    },
    "OTP_FAILED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "OTP_CODE_INCORRECT",
        "tbl_stage": "COMPLETED"
    },
    "CONSENT_ADDED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SUCCESS",
        "tbl_stage": "COMPLETED"
    },
    "KVK_CONSENT_ADDED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SUCCESS",
        "tbl_stage": "COMPLETED"
    },
    "SUBSCRIPTION_NOT_FOUND": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SYSTEM_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "VIA_SUBSCRIPTION_NOT_FOUND": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SYSTEM_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "INSUFFICIENT_VIA_CREDIT": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SYSTEM_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "CONSENT_STATUS_UPDATED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SUCCESS",
        "tbl_stage": "COMPLETED"
    },
    "CONSENT_STATUS_ALREADY_REJECTED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SYSTEM_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "CONSENT_NOT_FOUND": {
        "tbl_request_detail_id": 1,
        "tbl_status": "SYSTEM_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "UNEXPECTED_KEYWORD_SIZE": {
        "tbl_request_detail_id": 1,
        "tbl_status": "RET_KEYWORD_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "FIRST_KEYWORD_INVALID": {
        "tbl_request_detail_id": 1,
        "tbl_status": "RET_KEYWORD_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "BRAND_NOT_FOUND": {
        "tbl_request_detail_id": 1,
        "tbl_status": "RET_KEYWORD_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "THIRD_KEYWORD_INVALID": {
        "tbl_request_detail_id": 1,
        "tbl_status": "RET_KEYWORD_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "FOURTH_KEYWORD_INVALID": {
        "tbl_request_detail_id": 1,
        "tbl_status": "RET_KEYWORD_FAILURE",
        "tbl_stage": "COMPLETED"
    },
    "INVALID_REQUEST_ERROR": {
        "tbl_request_detail_id": 1,
        "tbl_status": "RET_KEYWORD_FAILURE",
        "tbl_stage": "COMPLETED"
    }
}

tbl_stage = [
    {
        "id": 1,
        "title": "START",
    },
    {
        "id": 2,
        "title": "ENQUEUE",
    },
    {
        "id": 3,
        "title": "CONSENT_REQUESTED",
    },
    {
        "id": 4,
        "title": "REQUEST_OPENED",
    },
    {
        "id": 5,
        "title": "COMPLETED",
    }
]

tbl_status = [
    {
        "id": 1,
        "title": "SUCCESS",
    },
    {
        "id": 2,
        "title": "PENDING",
    },
    {
        "id": 3,
        "title": "OTP_CODE_EXPIRED",
    },
    {
        "id": 4,
        "title": "OTP_CODE_INCORRECT",
    },
    {
        "id": 5,
        "title": "SHORT_URL_EXPIRED",
    },
    {
        "id": 8,
        "title": "SMS_OUT_FAILURE",
    },
    {
        "id": 10,
        "title": "SYSTEM_FAILURE",
    },
    {
        "id": 11,
        "title": "LINK_CLICK_TIMEOUT",
    },
    {
        "id": 16,
        "title": "RET_KEYWORD_FAILURE",
    }
]

form_ids = [
    {
        "id": 208,
        "iys_code": "113338"
    },
    {
        "id": 209,
        "iys_code": "603863"
    },
    {
        "id": 210,
        "iys_code": "604465"
    },
    {
        "id": 211,
        "iys_code": "610035"
    },
    {
        "id": 212,
        "iys_code": "613482"
    },
    {
        "id": 213,
        "iys_code": "619378"
    },
    {
        "id": 214,
        "iys_code": "621237"
    },
    {
        "id": 215,
        "iys_code": "622168"
    },
    {
        "id": 216,
        "iys_code": "623032"
    },
    {
        "id": 217,
        "iys_code": "631043"
    },
    {
        "id": 218,
        "iys_code": "631963"
    },
    {
        "id": 219,
        "iys_code": "641391"
    },
    {
        "id": 220,
        "iys_code": "643254"
    },
    {
        "id": 221,
        "iys_code": "651622"
    },
    {
        "id": 222,
        "iys_code": "657068"
    },
    {
        "id": 223,
        "iys_code": "658883"
    },
    {
        "id": 224,
        "iys_code": "662862"
    },
    {
        "id": 225,
        "iys_code": "664305"
    },
    {
        "id": 226,
        "iys_code": "668337"
    },
    {
        "id": 227,
        "iys_code": "673789"
    },
    {
        "id": 228,
        "iys_code": "674437"
    },
    {
        "id": 229,
        "iys_code": "675202"
    },
    {
        "id": 230,
        "iys_code": "676784"
    },
    {
        "id": 231,
        "iys_code": "677439"
    },
    {
        "id": 232,
        "iys_code": "677857"
    },
    {
        "id": 233,
        "iys_code": "685266"
    },
    {
        "id": 234,
        "iys_code": "685744"
    },
    {
        "id": 235,
        "iys_code": "690348"
    },
    {
        "id": 236,
        "iys_code": "692515"
    },
    {
        "id": 237,
        "iys_code": "699929"
    },
    {
        "id": 238,
        "iys_code": "716548"
    },
    {
        "id": 239,
        "iys_code": "731997"
    },
    {
        "id": 240,
        "iys_code": "740640"
    },
    {
        "id": 241,
        "iys_code": "743583"
    },
    {
        "id": 242,
        "iys_code": "755749"
    },
    {
        "id": 243,
        "iys_code": "768458"
    },
    {
        "id": 244,
        "iys_code": "774587"
    },
    {
        "id": 245,
        "iys_code": "779932"
    },
    {
        "id": 246,
        "iys_code": "999100"
    }
]

# delete from core.tbl_request tr
# delete from core.tbl_request_detail
# delete from core.tbl_transaction
# delete from core.tbl_request_history
# SELECT COUNT(*) FROM tbl_request tr
# SELECT COUNT(*) FROM tbl_request_detail trd
# SELECT COUNT(*) FROM tbl_transaction tt
# SELECT COUNT(*) FROM tbl_request_history rh
#
# select id, iys_code from manager.tbl_hs_template tht