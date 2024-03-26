# Define a mapping from source tables to target tables

migration_map = {
    "via_process": "tbl_request",
    "via_process_detail": "tbl_request_detail",
    "via_transaction": "tbl_transaction",
    "base_document":  "idler form_idye dönüşecek",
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
    'creation_date': 'request_date',
    'user_id': 'user_id',
    'iys_code': 'iys_code',
    'recipient': 'recipient',
    'recipient_type': 'recipient_type',
    'recipient_name': 'recipient_name',
    'recipient_id_number': 'recipient_id_number',
    'verification_type': 'source_id',
    'request_id': 'request_id',
    # 'form_id': 'form_id', her base_doc_id için bir form id oluşturulacak
    'source': 'source',
    'username': 'username'
}

via_process_detail_map = {
    'brand_code': 'brand_code',
    'operation_status': 'operation_status',
    'type': 'type_id',
    'operation_date_created': 'created_date',  # Renamed key for created_date
    'operation_date_updated': 'updated_date',  # Renamed key for updated_date
    # 'properties': 'properties'
}

via_transaction_map = {
    'current_via_credit': 'current_via_credit',
    'iys_code': 'iys_code',
    'transaction_amount': 'transaction_amount',
    'transaction_date': 'transaction_date',
    'transaction_type': 'transaction_type',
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
