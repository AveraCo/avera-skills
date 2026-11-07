> ## Documentation Index
> Fetch the complete documentation index at: https://developer.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Produce a Templated Document

Use this endpoint to combine Objects with Document Templates to produce PDF, DOCX or JPG output. Specify the request parameters as a JSON object in the body of the request.

If everything went smoothly, the response will contain a copy of the produced document in the output format you requested. Otherwise, the response will be a JSON object describing the error which occured.


# OpenAPI definition

```json
{
  "openapi": "3.0.0",
  "info": {
    "version": "1.0.0",
    "title": "Document Templates API",
    "description": "The Document Templates API combines Templates (MS Word documents) together with Objects (e.g. Job records) to produce documents in which the mergefields of the Template have been replaced with values from the Object. This is the system used internally by ServiceM8 to produce Quotes, Invoices etc for Jobs, but Addons can also use the Document Templates API to produce their own documents.\n"
  },
  "paths": {
    "/platform_produce_document": {
      "post": {
        "operationId": "produce_templated_document",
        "tags": [
          "Document Templates"
        ],
        "summary": "Produce a Templated Document",
        "description": "Use this endpoint to combine Objects with Document Templates to produce PDF, DOCX or JPG output. Specify the request parameters as a JSON object in the body of the request.\n\nIf everything went smoothly, the response will contain a copy of the produced document in the output format you requested. Otherwise, the response will be a JSON object describing the error which occured.\n",
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "objectType",
                  "objectUUID",
                  "templateType",
                  "outputFormat"
                ],
                "properties": {
                  "objectType": {
                    "type": "string",
                    "description": "The type of record to produce the template regarding (e.g. Job)"
                  },
                  "objectUUID": {
                    "type": "string",
                    "format": "uuid",
                    "description": "The record uuid to produce the template regarding. For a job record, this will be the job record's uuid."
                  },
                  "templateType": {
                    "type": "string",
                    "enum": [
                      "Quote",
                      "Work Order",
                      "Invoice"
                    ],
                    "description": "The type of template you would like to produce, can be “Quote”, “Work Order”, “Invoice”."
                  },
                  "templateUUID": {
                    "type": "string",
                    "format": "uuid",
                    "description": "If you have multiple template designs for a given template type, specify the template UUID to determine which template will be used to produce your document.\nThe templateUUID field is optional, if you do not specify a template UUID, your default template for the given template type will automatically be used. You can lookup available templateUUID by querying the DocumentTemplate endpoint.\n"
                  },
                  "outputFormat": {
                    "type": "string",
                    "enum": [
                      "pdf",
                      "docx",
                      "jpg"
                    ],
                    "description": "The output filetype you wish to receive your document template as, can be “pdf”, “docx” or “jpg”"
                  },
                  "storeToDiary": {
                    "type": "boolean",
                    "description": "Set this value to `true` if you would like a copy of the produced document template to be automatically attached to the job diary."
                  }
                }
              }
            }
          },
          "required": true
        },
        "responses": {
          "200": {
            "description": "Success",
            "content": {
              "application/json": {
                "schema": {
                  "type": "string",
                  "format": "binary"
                }
              },
              "application/octet-stream": {
                "schema": {
                  "type": "string",
                  "format": "binary"
                }
              }
            }
          },
          "400": {
            "description": "Bad Request",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Result"
                }
              },
              "application/octet-stream": {
                "schema": {
                  "$ref": "#/components/schemas/Result"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Result"
                }
              },
              "application/octet-stream": {
                "schema": {
                  "$ref": "#/components/schemas/Result"
                }
              }
            }
          },
          "500": {
            "description": "Internal Server Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Result"
                }
              },
              "application/octet-stream": {
                "schema": {
                  "$ref": "#/components/schemas/Result"
                }
              }
            }
          }
        }
      }
    }
  },
  "servers": [
    {
      "url": "https://api.servicem8.com"
    }
  ],
  "components": {
    "schemas": {
      "Result": {
        "type": "object",
        "properties": {
          "errorCode": {
            "type": "integer"
          },
          "message": {
            "type": "string"
          }
        }
      }
    }
  }
}
```