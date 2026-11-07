> ## Documentation Index
> Fetch the complete documentation index at: https://developer.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Retrieve a Job


			
#### OAuth Scope
This endpoint requires the following OAuth scope **read_jobs**.

			

# OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "ServiceM8 API",
    "description": "Move your app forward with the ServiceM8 API\n\n\n\n## Limits and Throttling\nTo ensure continuous quality of service, API usage can be subject to throttling. The throttle will be applied once an API consumer reaches a certain \nthreshold in terms of a maximum number of requests per minute. Most clients will never hit this threshold, but those that do, will get met by a \nHTTP 429 Too Many Requests response code. \n \nThere is a limit of 180 requests per minute, if you reach this you will receive a HTTP 429 with a text body of \"Number of allowed API requests per minute exceeded\".\nThere is a limit of 20000 requests per day, if you reach this you will receive a HTTP 429 with a text body of \"Number of allowed API requests per day exceeded\".\n\nWe encourage all API developers to anticipate this error, and take appropriate measures like e.g. using a cached value from a previous call, or passing on a message to the end user that gets subjected to this behaviour (if any).\n\nLimits are per Addon per account.\n",
    "termsOfService": "https://www.servicem8.com/terms-of-service",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://api.servicem8.com/api_1.0"
    }
  ],
  "security": [
    {
      "apiKey": []
    },
    {
      "oauth2": []
    }
  ],
  "paths": {
    "/job/{uuid}.json": {
      "get": {
        "tags": [
          "Jobs"
        ],
        "operationId": "getJobs",
        "summary": "Retrieve a Job",
        "description": "\n\t\t\t\n#### OAuth Scope\nThis endpoint requires the following OAuth scope **read_jobs**.\n\n\t\t\t",
        "security": [
          {
            "apiKey": []
          },
          {
            "oauth2": [
              "read_jobs"
            ]
          }
        ],
        "parameters": [
          {
            "name": "uuid",
            "in": "path",
            "description": "UUID of the Job",
            "required": true,
            "schema": {
              "type": "string",
              "format": "uuid"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Job record retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Job"
                },
                "examples": {
                  "success": {
                    "value": {
                      "created_by_staff_uuid": "123e4567-cfae-47bd-8501-23f94608521b",
                      "date": "YYYY-MM-DD",
                      "company_uuid": "123e4567-a74c-4c4d-8102-23f94645565b",
                      "billing_address": "string",
                      "status": "string",
                      "lng": "number",
                      "lat": "number",
                      "payment_date": "2026-03-01 12:00:00",
                      "payment_actioned_by_uuid": "123e4567-4ac5-439d-9e29-23f9497c917b",
                      "payment_method": "string",
                      "payment_amount": "string",
                      "category_uuid": "123e4567-135d-4eda-9c30-23f9439ab09b",
                      "payment_note": "string",
                      "geo_is_valid": "string",
                      "purchase_order_number": "string",
                      "invoice_sent": "string",
                      "invoice_sent_stamp": "2026-03-01 12:00:00",
                      "ready_to_invoice": "string",
                      "ready_to_invoice_stamp": "string",
                      "geo_country": "string",
                      "geo_postcode": "string",
                      "geo_state": "string",
                      "geo_city": "string",
                      "geo_street": "string",
                      "geo_number": "string",
                      "queue_uuid": "123e4567-7677-49f2-b85f-23f946c0f0bb",
                      "queue_expiry_date": "2026-03-01 12:00:00",
                      "queue_assigned_staff_uuid": "123e4567-9b3a-4720-8f27-23f94b79908b",
                      "badges": "string",
                      "quote_date": "2026-03-01 12:00:00",
                      "quote_sent": "string",
                      "quote_sent_stamp": "2026-03-01 12:00:00",
                      "work_order_date": "2026-03-01 12:00:00",
                      "active_network_request_uuid": "string",
                      "related_knowledge_articles": "string",
                      "uuid": "123e4567-8944-4763-8b13-23f9477acddb",
                      "active": 1,
                      "edit_date": "2026-03-01 12:00:00",
                      "job_address": "string",
                      "job_description": "string",
                      "work_done_description": "string",
                      "generated_job_id": "string",
                      "total_invoice_amount": "string",
                      "payment_processed": "string",
                      "payment_processed_stamp": "2026-03-01 12:00:00",
                      "payment_received": "string",
                      "payment_received_stamp": "2026-03-01 12:00:00",
                      "completion_date": "2026-03-01 12:00:00",
                      "completion_actioned_by_uuid": "123e4567-5acd-4f56-a123-23f94e9c86fb",
                      "unsuccessful_date": "2026-03-01 12:00:00",
                      "job_is_scheduled_until_stamp": "2026-03-01 12:00:00"
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Bad Request - The request is malformed or contains invalid parameters",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                },
                "examples": {
                  "badRequest": {
                    "value": {
                      "errorCode": "1000",
                      "message": "An error occurred completing your request"
                    }
                  }
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized - Authentication credentials are missing or invalid",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/AuthenticationError"
                },
                "examples": {
                  "unauthorized": {
                    "value": {
                      "errorCode": "401",
                      "message": "Authentication failed. Please check your API key or OAuth token."
                    }
                  }
                }
              }
            }
          },
          "403": {
            "description": "Forbidden - You don't have permission to access this resource",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ForbiddenError"
                },
                "examples": {
                  "forbidden": {
                    "value": {
                      "errorCode": "403",
                      "message": "Access forbidden. You don't have permission to access this resource."
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Not Found - The requested record does not exist or has been deleted",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/NotFoundError"
                },
                "examples": {
                  "notFound": {
                    "value": {
                      "errorCode": "404",
                      "message": "Resource not found. The requested record does not exist or has been deleted."
                    }
                  }
                }
              }
            }
          },
          "429": {
            "description": "Too Many Requests - You have exceeded the rate limit",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/RateLimitError"
                },
                "examples": {
                  "rateLimitMinute": {
                    "value": {
                      "errorCode": 429,
                      "message": "Number of allowed API requests per minute exceeded"
                    }
                  },
                  "rateLimitDay": {
                    "value": {
                      "errorCode": 429,
                      "message": "Number of allowed API requests per day exceeded"
                    }
                  }
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error - An unexpected error occurred on the server",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                },
                "examples": {
                  "serverError": {
                    "value": {
                      "errorCode": 500,
                      "message": "An unexpected error occurred. Please try again later."
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "securitySchemes": {
      "apiKey": {
        "type": "apiKey",
        "name": "X-Api-Key",
        "in": "header"
      },
      "oauth2": {
        "type": "oauth2",
        "flows": {
          "authorizationCode": {
            "authorizationUrl": "https://api.servicem8.com/oauth/authorize",
            "tokenUrl": "https://api.servicem8.com/oauth/access_token",
            "scopes": {
              "staff_locations": "Access to real-time GPS information about staff",
              "staff_activity": "Access to clock on, lunch break and clock off information about staff",
              "publish_sms": "Access to send SMS messages to customers and/or staff on your behalf. Note sending SMS messages will incur account charges.",
              "publish_email": "Access to send Email messages to customers and/or staff on your behalf",
              "vendor": "Access to basic account information",
              "vendor_logo": "Access to account logo",
              "vendor_email": "Access to account holder email address",
              "read_locations": "Read-only access to Location Endpoint",
              "manage_locations": "Full access to Location Endpoint",
              "read_staff": "Read-only access to Staff Endpoint",
              "manage_staff": "Full access to Staff Endpoint",
              "read_customers": "Read-only access to Company Endpoint",
              "manage_customers": "Full access to Company Endpoint",
              "read_customer_contacts": "Read-only access to CompanyContact Endpoint",
              "manage_customer_contacts": "Full access to CompanyContact Endpoint",
              "read_jobs": "Read-only access to Job Endpoint",
              "manage_jobs": "Full access to Job Endpoint",
              "create_jobs": "Ability to create jobs on behalf of account. Note creating jobs may incur account charges.",
              "read_job_contacts": "Read-only access to JobContact Endpoint",
              "manage_job_contacts": "Full access to JobContact Endpoint",
              "read_job_materials": "Read-only access to JobMaterials Endpoint",
              "manage_job_materials": "Full access to JobMaterials Endpoint",
              "read_job_categories": "Read-only access to Categories Endpoint",
              "manage_job_categories": "Full access to Categories Endpoint",
              "read_job_queues": "Read-only access to Job Queues Endpoint",
              "manage_job_queues": "Full access to Job Queues Endpoint",
              "read_tasks": "Read-only access to Tasks Endpoint",
              "manage_tasks": "Full access to Tasks Endpoint",
              "read_schedule": "Read-only access to JobActivity Endpoint",
              "manage_schedule": "Full access to JobActivity Endpoint",
              "read_inventory": "Read-only access to Materials Endpoint",
              "manage_inventory": "Full access to Materials Endpoint",
              "read_job_notes": "Read-only access to job notes",
              "publish_job_notes": "Ability to add new job notes",
              "read_job_photos": "Read-only access to job photos",
              "publish_job_photos": "Ability to add new job photos",
              "read_attachments": "Read-only access to Attachments Endpoint",
              "manage_attachments": "Full access to Attachments Endpoint",
              "read_inbox": "Read-only access to inbox messages",
              "read_messages": "Read-only access to staff messages",
              "manage_notifications": "Ability to read notifications and mark as read",
              "manage_templates": "Full-access to email, sms and document templates",
              "manage_badges": "Full-access to create/modify job badges",
              "read_assets": "Read-only access to Assets Endpoint",
              "manage_assets": "Full access to Assets Endpoint",
              "read_knowledge_base": "Read-only access to Knowledge Base Endpoint",
              "manage_knowledge_base": "Full access to Knowledge Base Endpoint"
            }
          }
        }
      }
    },
    "schemas": {
      "Error": {
        "type": "object",
        "properties": {
          "errorCode": {
            "type": "number",
            "format": "int32",
            "example": "1000"
          },
          "message": {
            "type": "string",
            "example": "An error occurred completing your request"
          }
        }
      },
      "RateLimitError": {
        "type": "object",
        "properties": {
          "errorCode": {
            "type": "number",
            "format": "int32",
            "example": "429"
          },
          "message": {
            "type": "string",
            "example": "Number of allowed API requests per minute exceeded"
          }
        }
      },
      "AuthenticationError": {
        "type": "object",
        "properties": {
          "errorCode": {
            "type": "number",
            "format": "int32",
            "example": "401"
          },
          "message": {
            "type": "string",
            "example": "Authentication failed. Please check your API key or OAuth token."
          }
        }
      },
      "ForbiddenError": {
        "type": "object",
        "properties": {
          "errorCode": {
            "type": "number",
            "format": "int32",
            "example": "403"
          },
          "message": {
            "type": "string",
            "example": "Access forbidden. You don't have permission to access this resource."
          }
        }
      },
      "NotFoundError": {
        "type": "object",
        "properties": {
          "errorCode": {
            "type": "number",
            "format": "int32",
            "example": "404"
          },
          "message": {
            "type": "string",
            "example": "Resource not found. The requested record does not exist or has been deleted."
          }
        }
      },
      "Job": {
        "type": "object",
        "properties": {
          "created_by_staff_uuid": {
            "description": "UUID of the staff member who created this job. Records which staff member initially added the job to the system.",
            "format": "uuid",
            "example": "123e4567-23ec-4462-bee3-23f949ed284b",
            "type": "string"
          },
          "date": {
            "description": "The date the job was created or scheduled. Used for organizing jobs chronologically and for reference in reports.",
            "example": "YYYY-MM-DD",
            "type": "string"
          },
          "company_uuid": {
            "description": "UUID reference to the client/company record associated with this job. Links the job to a client in the system, establishing the client-job relationship for billing and contact purposes.",
            "format": "uuid",
            "example": "123e4567-1e80-4b40-ae96-23f94a2e5b3b",
            "type": "string"
          },
          "billing_address": {
            "description": "The address where invoices and billing information should be sent. If not specified, defaults to the job address.",
            "type": "string",
            "maxLength": 500
          },
          "status": {
            "description": "Current status of the job. Controls where the Job appears in the Dispatch Board..  Valid values are [Quote,Work Order,Unsuccessful,Completed]",
            "enum": [
              "Quote",
              "Work Order",
              "Unsuccessful",
              "Completed"
            ],
            "type": "string",
            "maxLength": 20
          },
          "lng": {
            "description": "The longitude coordinate of the job location. (Read only)",
            "type": "number",
            "format": "float"
          },
          "lat": {
            "description": "The latitude coordinate of the job location. (Read only)",
            "type": "number",
            "format": "float"
          },
          "payment_date": {
            "description": "Not used. Refer to JobPayment endpoint.",
            "example": "2026-03-01 12:00:00",
            "type": "string"
          },
          "payment_actioned_by_uuid": {
            "description": "Not used. Refer to JobPayment endpoint.",
            "format": "uuid",
            "example": "123e4567-764a-4868-9a03-23f94df4c6db",
            "type": "string"
          },
          "payment_method": {
            "description": "Not used. Refer to JobPayment endpoint.",
            "type": "string"
          },
          "payment_amount": {
            "description": "Not used. Refer to JobPayment endpoint.",
            "type": "string"
          },
          "category_uuid": {
            "description": "UUID reference to the job category this job belongs to. Categories help organize jobs by type of work or department.",
            "format": "uuid",
            "example": "123e4567-3240-4ca3-9b58-23f94e0fc73b",
            "type": "string"
          },
          "payment_note": {
            "description": "Not used. Refer to JobPayment endpoint.",
            "type": "string"
          },
          "geo_is_valid": {
            "description": "Indicates whether the geocoding for the job address is valid. If this is false, the lat, lng, and other geo_ fields should not be used. (Read only).  Valid values are [0,1]",
            "type": "integer",
            "enum": [
              0,
              1
            ]
          },
          "purchase_order_number": {
            "description": "Client purchase order reference number for this job. Used for cross-referencing with external accounting or order management systems.",
            "type": "string",
            "maxLength": 100
          },
          "invoice_sent": {
            "description": "Indicates whether an invoice has been sent for this job..  Valid values are [0,1]",
            "type": "integer",
            "enum": [
              0,
              1
            ]
          },
          "invoice_sent_stamp": {
            "description": "The date and time when the invoice was sent. (Read only)",
            "example": "2026-03-01 12:00:00",
            "type": "string"
          },
          "ready_to_invoice": {
            "description": "DEPRECATED"
          },
          "ready_to_invoice_stamp": {
            "description": "DEPRECATED"
          },
          "geo_country": {
            "description": "The country field of the job address. (Read only)",
            "type": "string"
          },
          "geo_postcode": {
            "description": "The postcode/ZIP code field of the job address. (Read only)",
            "type": "string"
          },
          "geo_state": {
            "description": "The state/province field of the job address. (Read only)",
            "type": "string"
          },
          "geo_city": {
            "description": "The city/suburb field of the job address. (Read only)",
            "type": "string"
          },
          "geo_street": {
            "description": "The street name field of the job address. (Read only)",
            "type": "string"
          },
          "geo_number": {
            "description": "The street number field of the job address. (Read only)",
            "type": "string"
          },
          "queue_uuid": {
            "description": "The UUID of the queue this job belongs to.",
            "format": "uuid",
            "example": "123e4567-48c4-42ab-8966-23f94bb4942b",
            "type": "string"
          },
          "queue_expiry_date": {
            "description": "The date and time when the job expires from the queue.",
            "example": "2026-03-01 12:00:00",
            "type": "string"
          },
          "queue_assigned_staff_uuid": {
            "description": "The UUID of the staff member assigned to this job in the queue.",
            "format": "uuid",
            "example": "123e4567-4ef4-4d41-859d-23f94831bd3b",
            "type": "string"
          },
          "badges": {
            "description": "JSON Array of Badge UUIDs",
            "type": "string"
          },
          "quote_date": {
            "description": "The date and time that the job status was changed to Quote.",
            "example": "2026-03-01 12:00:00",
            "type": "string"
          },
          "quote_sent": {
            "description": "Boolean flag indicating whether a quote has been sent to the client for this job..  Valid values are [0,1]",
            "type": "integer",
            "enum": [
              0,
              1
            ]
          },
          "quote_sent_stamp": {
            "description": "Timestamp when the quote was sent to the client. Format is YYYY-MM-DD HH:MM:SS. (Read only)",
            "example": "2026-03-01 12:00:00",
            "type": "string"
          },
          "work_order_date": {
            "description": "The date and time that the job status was changed to Work Order.",
            "example": "2026-03-01 12:00:00",
            "type": "string"
          },
          "active_network_request_uuid": {
            "description": "DEPRECATED"
          },
          "related_knowledge_articles": {
            "description": "DEPRECATED"
          },
          "uuid": {
            "format": "uuid",
            "description": "Unique identifier for this record",
            "example": "123e4567-3be0-4db3-9ec1-23f94b16af9b",
            "type": "string"
          },
          "active": {
            "enum": [
              0,
              1
            ],
            "type": "integer",
            "default": 1,
            "description": "Record active/deleted flag.  Valid values are [0,1]"
          },
          "edit_date": {
            "example": "2026-03-01 12:00:00",
            "readOnly": true,
            "description": "Timestamp at which record was last modified"
          },
          "job_address": {
            "type": "string",
            "description": "Physical address where the job is to be performed. This address is used for geocoding to place the job on the map.",
            "maxLength": 500
          },
          "job_description": {
            "type": "string"
          },
          "work_done_description": {
            "type": "string",
            "description": "Email Address"
          },
          "generated_job_id": {
            "type": "string",
            "description": "System-generated unique job identifier. This is read-only and automatically assigned when a job is created. (Read only)"
          },
          "total_invoice_amount": {
            "type": "string",
            "description": "The total amount to be invoiced for this job. (Read only)"
          },
          "payment_processed": {
            "type": "integer",
            "description": "Indicates whether the job has been exported to the connected Accounting Package..  Valid values are [0,1]",
            "enum": [
              0,
              1
            ]
          },
          "payment_processed_stamp": {
            "example": "2026-03-01 12:00:00",
            "type": "string",
            "description": "The date and time the job has been exported to the connected Accounting Package. (Read only)"
          },
          "payment_received": {
            "type": "integer",
            "description": "Indicates whether full payment has been received for this job..  Valid values are [0,1]",
            "enum": [
              0,
              1
            ]
          },
          "payment_received_stamp": {
            "example": "2026-03-01 12:00:00",
            "type": "string",
            "description": "The date and time when full payment was received. (Read only)"
          },
          "completion_date": {
            "example": "2026-03-01 12:00:00",
            "type": "string",
            "description": "The date and time that the job status was changed to Completed."
          },
          "completion_actioned_by_uuid": {
            "format": "uuid",
            "example": "123e4567-39cc-4284-a77c-23f9428e6feb",
            "type": "string",
            "description": "UUID of the staff member who marked this job as completed. References a staff record in the system. (Read only)"
          },
          "unsuccessful_date": {
            "example": "2026-03-01 12:00:00",
            "type": "string",
            "description": "The date and time that the job status was changed to Unsuccessful."
          },
          "job_is_scheduled_until_stamp": {
            "example": "2026-03-01 12:00:00",
            "type": "string",
            "description": "The end date/time of the last scheduled activity for this job. After this date, the job is considered Unscheduled. (Read only)"
          }
        },
        "required": [
          "status"
        ]
      }
    }
  },
  "x-speakeasy-retries": {
    "strategy": "backoff",
    "backoff": {
      "initialInterval": 500,
      "maxInterval": 60000,
      "maxElapsedTime": 3600000,
      "exponent": 1.5
    },
    "statusCodes": [
      "5XX",
      "429"
    ],
    "retryConnectionErrors": true
  },
  "tags": [
    {
      "name": "Jobs",
      "description": "Operations related to Jobs"
    }
  ]
}
```