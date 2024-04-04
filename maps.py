# Define a mapping from source tables to target tables

migration_map = {
    # "via_process": "tbl_request",
    "via_process_detail": "tbl_request_detail",
    # "via_transaction": "tbl_transaction",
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
    'username': 'username'
}

via_process_detail_map = {
    'via_process_id': 'request_id',
    'brand_code': 'brand_code',
    'operation_status': 'operation_status',  # No_opertaıon onay
    'type': 'type_id',  # tbl_consent_type_choices, type_name
    'operation_date': 'created_date',  # Renamed key for created_date
    'properties': 'properties'  # otp_id, response_otp_code
}

via_transaction_map = {
    'id': 'id',
    'current_via_credit': 'current_via_credit',
    'iys_code': 'iys_code',
    'transaction_amount': 'transaction_amount',
    'transaction_date': 'transaction_date',
    'transaction_type': 'transaction_type',  # 0 -> TOP_UP, 1 -> EXPENDITURE
    'via_process_request_id': 'request_id',
    # tbl_request den request_id ile eşleştirip idsini alıp request_id olarak yaz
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
# via_process de request_statusa bak
#
# # tbl_request_history
# via_process_request_status_map = {
#     [
#         {
#             "CLARIFICATION_SENT": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SUCCESS"
#             },
#             "OTP_CODE_SENT": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SUCCESS"
#             },
#             "OTP_CONFIRMED": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SYSTEM_FAILURE"
#             },
#             "OTP_TIMEOUT": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "OTP_CODE_EXPIRED"
#             },
#             "OTP_FAILED": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "OTP_CODE_INCORRECT"
#             },
#             "CONSENT_ADDED": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SUCCESS"
#             },
#             "KVK_CONSENT_ADDED": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SUCCESS"
#             },
#             "SUBSCRIPTION_NOT_FOUND": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SYSTEM_FAILURE"
#             },
#             "VIA_SUBSCRIPTION_NOT_FOUND": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SYSTEM_FAILURE"
#             },
#             "INSUFFICIENT_VIA_CREDIT": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SYSTEM_FAILURE"
#             },
#             "CONSENT_STATUS_UPDATED": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SUCCESS"
#             },
#             "CONSENT_STATUS_ALREADY_REJECTED": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SYSTEM_FAILURE"
#             },
#             "CONSENT_NOT_FOUND": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "SYSTEM_FAILURE"
#             },
#             "UNEXPECTED_KEYWORD_SIZE": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "RET_KEYWORD_FAILURE"
#             },
#             "FIRST_KEYWORD_INVALID": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "RET_KEYWORD_FAILURE"
#             },
#             "BRAND_NOT_FOUND": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "RET_KEYWORD_FAILURE"
#             },
#             "THIRD_KEYWORD_INVALID": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "RET_KEYWORD_FAILURE"
#             },
#             "FOURTH_KEYWORD_INVALID": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "RET_KEYWORD_FAILURE"
#             },
#             "INVALID_REQUEST_ERROR": {
#                 "tbl_request_detail_id": 1,
#                 "tbl_status": "COMPLETED",
#                 "tbl_stage": "RET_KEYWORD_FAILURE"
#             }
#         }
#     ]
# }
