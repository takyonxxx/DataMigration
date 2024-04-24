via_process = {
    "types": "",
    "user_ip": "",
    "consent_pd": "",
    "user_id": "",
    "request_status": "",
    "approving_user_ip": "",
    "brand_codes": "",
    "otp_code_retry_count": "",
    "request_id": "",
    "id": "",
    "last_update_date": "",
    "base_doc_id": "",
    "consent_cm": "",
    "creation_date": "",
    "recipient_name": "",
    "title": "",
    "short_url": "",
    "source": "",
    "user_type": "",
    "otp_id": "",
    "verification_type": "",
    "is_mail": "",
    "base_doc_link": "",
    "via_credit_used": "",
    "is_call": "",
    "is_msg": "",
    "recipient": "",
    "otp_code_request_time": "",
    "recipient_type": "",
    "iys_code": "",
    "recipient_id_number": "",
    "service_provider_short_name": "",
    "approval_url": "",
    "response_otp_code": "",
    "username": ""
}

via_process_detail = {
    "recipient_id_number": "character varying",
    "operation_type": "character varying",
    "consent_date": "timestamp without time zone",
    "transaction_id": "character varying",
    "id": "integer",
    "via_process_id": "integer",
    "iys_code": "integer",
    "operation_status": "character varying",
    "recipient": "character varying",
    "title": "character varying",
    "operation_date": "timestamp without time zone",
    "type": "character varying",
    "recipient_name": "character varying",
    "source": "character varying",
    "via_transaction_id": "integer",
    "brand_code": "character varying",
    "recipient_type": "character varying",
    "via_subscription_id": "integer"
}

via_transaction = {
    "via_process_request_id": "character varying",
    "title": "character varying",
    "username": "character varying",
    "user_id": "character varying",
    "brand_codes": "character varying",
    "user_type": "character varying",
    "id": "integer",
    "iys_code": "integer",
    "transaction_type": "integer",
    "transaction_date": "timestamp without time zone",
    "current_via_credit": "integer",
    "iys_via_subscription_id": "character varying",
    "transaction_detail_type": "character varying",
    "transaction_amount": "integer"
}

properties = {
    "type": "MESAJ",
    "title": "MüşteriS - 151",
    "status": "ONAY",
    "userId": "e3192fb0-e3aa-4a65-92af-a5dd40b9de6a",
    "userIp": "212.253.125.173",
    "iysCode": "630157",
    "shortUrl": "https://viamanager.sandbox.iys.org.tr/wTssB7C",
    "userType": "HS",
    "recipient": "DA8ug+S2iQfR9VIe3XzQQw==",
    "requestId": "50945cbf5e0bd4c032ccfc48a1248579",
    "brandCodes": "[630157]",
    "documentId": "294",
    "approvalUrl": None,
    "approvingIp": "212.253.125.173",
    "consentDate": "2024-02-16 11:07:01",
    "documentLink": "https://minio.vkk.io/via-manager-sandbox/folder/iys_code/630157/ETK/test.pdf",
    "otpRetryCount": 0,
    "recipientName": None,
    "recipientType": "BIREYSEL",
    "transactionId": "97bbb07ad5c0aa52fd2cbe8bdf643ba70ac0a12ec6ebe3e054013e60c1218495",
    "viaCreditUsed": 1,
    "otpCodeVerified": True,
    "baseDocumentLink": "https://viamanager.sandbox.iys.org.tr/ICtbtta",
    "recipientIdNumber": None,
    "otpCodeRequestTime": "2024-02-16 11:07:02",
    "managerUpdateFields": None,
    "serviceProviderShortName": "Test-A.Ş",
    "notificationResponseOidList": {
        "etkOid": "71c80318-be77-4ca6-b567-cbded157f7bc",
        "kvkOid": None
    },
    "notificationResponseOtpCodeList": {
        "etkResponseOtpCode": "681924",
        "kvkResponseOtpCode": None
    }
}


via_process_notification_map = {

    "if (consent_cm)": {
        "otp_id": "tbl_request_detail  -> properties -> notificationResponseOidList -> etkOid",
        "response_otp_code": "tbl_request_detail -> properties -> notificationResponseOtpCodeList -> etkResponseOtpCode"
    },
    "if (consent_pd)": {
        "otp_id": "tbl_request_detail  -> properties -> notificationResponseOidList -> kvkOid",
        "response_otp_code": "tbl_request_detail -> properties -> notificationResponseOtpCodeList -> kvkResponseOtpCode"
    }
}

via_process_request_status_map = {
    "CLARIFICATION_SENT": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SUCCESS"
    },
    "OTP_CODE_SENT": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SUCCESS"
    },
    "OTP_CONFIRMED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SYSTEM_FAILURE"
    },
    "OTP_TIMEOUT": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "OTP_CODE_EXPIRED"
    },
    "OTP_FAILED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "OTP_CODE_INCORRECT"
    },
    "CONSENT_ADDED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SUCCESS"
    },
    "KVK_CONSENT_ADDED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SUCCESS"
    },
    "SUBSCRIPTION_NOT_FOUND": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SYSTEM_FAILURE"
    },
    "VIA_SUBSCRIPTION_NOT_FOUND": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SYSTEM_FAILURE"
    },
    "INSUFFICIENT_VIA_CREDIT": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SYSTEM_FAILURE"
    },
    "CONSENT_STATUS_UPDATED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SUCCESS"
    },
    "CONSENT_STATUS_ALREADY_REJECTED": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SYSTEM_FAILURE"
    },
    "CONSENT_NOT_FOUND": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "SYSTEM_FAILURE"
    },
    "UNEXPECTED_KEYWORD_SIZE": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "RET_KEYWORD_FAILURE"
    },
    "FIRST_KEYWORD_INVALID": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "RET_KEYWORD_FAILURE"
    },
    "BRAND_NOT_FOUND": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "RET_KEYWORD_FAILURE"
    },
    "THIRD_KEYWORD_INVALID": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "RET_KEYWORD_FAILURE"
    },
    "FOURTH_KEYWORD_INVALID": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "RET_KEYWORD_FAILURE"
    },
    "INVALID_REQUEST_ERROR": {
        "tbl_request_detail_id": 1,
        "tbl_status": "COMPLETED",
        "tbl_stage": "RET_KEYWORD_FAILURE"
    }
}

verificationType = {
    "SMS_OTP": {
        "id": 1,
        "title": "SMS_OTP"
    },
    "EPOSTA_OTP": {
        "id": 2,
        "title": "EPOSTA_OTP"
    },
    "CITIZEN_SMS_REQUEST": {
        "id": 8,
        "title": "SMS_RED"
    },
    "CITIZEN_EMAIL_REQUEST": {
        "id": 9,
        "title": "URL_RED"
    },
    "SMS_SHORTURL": {
        "id": 3,
        "title": "SMS_SHORTURL"
    },
    "EPOSTA_SHORTURL": {
        "id": 4,
        "title": "EPOSTA_SHORTURL"
    },
    "EPOSTA_APPROVALURL": {
        "id": 6,
        "title": "EPOSTA_APPROVALURL"
    }
}

tbl_consent_type_choices = {
    "EPOSTA": {
        "id": 3,
        "title": "EPOSTA"
    },
    "ARAMA": {
        "id": 1,
        "title": "ARAMA"
    },
    "MESAJ": {
        "id": 2,
        "title": "MESAJ"
    },
    "AYDINLATMA_METNI": {
        "id": 4,
        "title": "AYDINLATMA_METNI"
    },
    "YURTDISI_AKTARIM": {
        "id": 6,
        "title": "YURTDISI_AKTARIM"
    },
    "ACIK_RIZA_METNI": {
        "id": 5,
        "title": "ACIK_RIZA_METNI"
    }
}