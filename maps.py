# Define a mapping from source tables to target tables

migration_map = {
    "via_process": "tbl_request",
    "via_process_detail": "tbl_request_detail",
    "via_transaction": "tbl_transaction",
    # "base_document": "otomatik yeni form oluşturulacak",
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

via_process_column_map = {
    'creation_date': 'request_date',
    'user_id': 'user_id',
    'iys_code': 'iys_code',
    'recipient': 'recipient',
    'recipient_type': 'recipient_type',
    'recipient_name': 'recipient_name',
    'recipient_id_number': 'recipient_id_number',
    'verification_type': 'source_id',
    'request_id': 'request_id',
    'form_id': 'form_id',  # manage from code
    'source': 'source',
    'username': 'username'
}

via_process_detail_column_map = {
    'brand_code': 'request_id',
    'operation_status': 'brand_code',
    'type': 'operation_status',
    'operation_date1': 'type_id',
    'operation_date2': 'created_date',
    'operation_date3': 'updated_date',
    'properties': 'properties'  # manage from code
}

via_transaction_column_map = {
    'current_via_credit': 'current_via_credit',
    'iys_code': 'iys_code',
    'transaction_amount': 'transaction_amount',
    'transaction_date': 'transaction_date',
    'transaction_type': 'transaction_type',
    'via_process_request_id': 'request_id',
    'iys_via_subscription_id': 'iys_via_subscription_id'
}
