# Blackprint Backend API — Payload Reference

Auto-generated from `api.txt`, matched against [staging OpenAPI](https://staging.blackprint.ai/docs).

| Setting | Value |
|---------|-------|
| Base URL | `PUBLIC_BACKEND_BASE_URL` |
| Auth header | `Authorization: Bearer <authToken>` |
| OpenAPI | https://staging.blackprint.ai/openapi.json |

---

## Authentication & user

### `POST /user/signin`
- **Constant:** `SIGN_IN`
- **Usage:** [`pages/api/auth/signin.ts`](../src/pages/api/auth/signin.ts)
- **Summary:** Signin
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    },
    "password": {
      "type": "string",
      "minLength": 1,
      "title": "Password",
      "description": "Password is required"
    }
  },
  "type": "object",
  "required": [
    "email",
    "password"
  ],
  "title": "SigninRequest",
  "description": "Schema for user signin request"
}
```

### `POST /user/signup`
- **Constant:** `SIGN_UP`
- **Usage:** [`pages/signup/_services/signup.ts`](../src/pages/signup/_services/signup.ts)
- **Summary:** Signup
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    },
    "password": {
      "type": "string",
      "minLength": 6,
      "title": "Password",
      "description": "Password must be at least 6 characters long"
    },
    "name": {
      "type": "string",
      "minLength": 2,
      "title": "Name",
      "description": "Name must be at least 2 characters long"
    }
  },
  "type": "object",
  "required": [
    "email",
    "password",
    "name"
  ],
  "title": "SignupRequest",
  "description": "Schema for user signup request"
}
```

### `POST /user/verify`
- **Constant:** `VERIFY_USER`
- **Usage:** [`pages/verify/_services/verify.ts`](../src/pages/verify/_services/verify.ts)
- **Summary:** Verify User
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    },
    "token": {
      "type": "string",
      "minLength": 1,
      "title": "Token",
      "description": "Token is required"
    }
  },
  "type": "object",
  "required": [
    "email",
    "token"
  ],
  "title": "VerifyUserRequest",
  "description": "Schema for user verification request"
}
```

### `POST /user/resend-verification`
- **Constant:** `RESEND_VERIFICATION`
- **Usage:** [`pages/verify/_services/verify.ts`](../src/pages/verify/_services/verify.ts)
- **Summary:** Resend Verification
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    }
  },
  "type": "object",
  "required": [
    "email"
  ],
  "title": "ResendVerificationRequest",
  "description": "Schema for resending verification email"
}
```

### `POST /user/forgot-password`
- **Constant:** `FORGOT_PASSWORD`
- **Usage:** [`services/forgotPassword.ts`](../src/services/forgotPassword.ts)
- **Summary:** Forgot Password
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    }
  },
  "type": "object",
  "required": [
    "email"
  ],
  "title": "ForgotPasswordRequest",
  "description": "Schema for forgot password request"
}
```

### `POST /user/confirm-password-update`
- **Constant:** `RESET_PASSWORD`
- **Usage:** [`services/forgotPasswordVerify.ts`](../src/services/forgotPasswordVerify.ts)
- **Summary:** Confirm Password Update
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    },
    "token": {
      "type": "string",
      "minLength": 1,
      "title": "Token",
      "description": "Token is required"
    },
    "new_password": {
      "type": "string",
      "minLength": 6,
      "title": "New Password",
      "description": "Password must be at least 6 characters long"
    }
  },
  "type": "object",
  "required": [
    "email",
    "token",
    "new_password"
  ],
  "title": "ConfirmPasswordUpdateRequest",
  "description": "Schema for password update confirmation"
}
```

### `POST /user/profile`
- **Constant:** `PROFILE`
- **Usage:** [`services/updateUserProfile.ts`](../src/services/updateUserProfile.ts)
- **Note:** api.txt uses POST /user/profile; staging exposes PUT /user/updateuser
- **OpenAPI path:** `/user/updateuser`
- **Summary:** Update User
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "name": {
      "anyOf": [
        {
          "type": "string",
          "minLength": 2
        },
        {
          "type": "null"
        }
      ],
      "title": "Name",
      "description": "Name must be at least 2 characters long"
    },
    "company": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Company"
    },
    "industry": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Industry"
    },
    "email": {
      "anyOf": [
        {
          "type": "string",
          "format": "email"
        },
        {
          "type": "null"
        }
      ],
      "title": "Email"
    },
    "password": {
      "anyOf": [
        {
          "type": "string",
          "minLength": 6
        },
        {
          "type": "null"
        }
      ],
      "title": "Password",
      "description": "Password must be at least 6 characters long"
    },
    "status": {
      "anyOf": [
        {
          "type": "integer",
          "maximum": 1.0,
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Status",
      "description": "Status must be 0 or 1"
    }
  },
  "type": "object",
  "title": "UserUpdateRequest",
  "description": "Schema for updating user profile"
}
```

### `GET /user/getuser`
- **Constant:** `USER_DETAILS`
- **Usage:** [`services/getUser.ts`](../src/services/getUser.ts)
- **Summary:** Get Current User
- **Payload:** none

### `GET /user/settings/`
- **Constant:** `USER_SETTINGS`
- **Usage:** [`services/userSettings.ts`](../src/services/userSettings.ts)
- **Summary:** Get User Settings
- **Payload:** none

### `POST /user/settings/`
- **Constant:** `USER_SETTINGS`
- **Usage:** Create setting
- **Summary:** Create User Setting
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "name": {
      "type": "string",
      "maxLength": 255,
      "minLength": 1,
      "title": "Name"
    },
    "config": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config"
    },
    "status": {
      "type": "integer",
      "title": "Status",
      "default": 1
    }
  },
  "type": "object",
  "required": [
    "name"
  ],
  "title": "UserSettingsCreateRequest"
}
```

### `PUT /user/settings/{id}`
- **Constant:** `USER_SETTINGS`
- **Usage:** Update setting
- **OpenAPI path:** `/user/settings/{setting_id}`
- **Summary:** Update User Setting
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "name": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 255,
          "minLength": 1
        },
        {
          "type": "null"
        }
      ],
      "title": "Name"
    },
    "config": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config"
    },
    "status": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Status"
    }
  },
  "type": "object",
  "title": "UserSettingsUpdateRequest"
}
```

**Path parameters:**
```json
{
  "setting_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

### `GET /user/questionare/`
- **Constant:** `QUESTIONNAIRE`
- **Usage:** [`pages/questionnaire/_services/questionnaire.ts`](../src/pages/questionnaire/_services/questionnaire.ts)
- **Summary:** Get Questionnaire
- **Payload:** none

### `POST /user/questionare/`
- **Constant:** `QUESTIONNAIRE`
- **Usage:** [`pages/questionnaire/_services/questionnaire.ts`](../src/pages/questionnaire/_services/questionnaire.ts)
- **Summary:** Create Questionnaire
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "bp_company_name": {
      "type": "string",
      "title": "Bp Company Name",
      "description": "Company name must be at least 2 characters long"
    },
    "bp_user_type": {
      "type": "string",
      "title": "Bp User Type",
      "description": "User type must be at least 2 characters long"
    },
    "bp_category": {
      "type": "string",
      "title": "Bp Category",
      "description": "Category must be at least 2 characters long"
    },
    "bp_product": {
      "type": "string",
      "title": "Bp Product",
      "description": "Product must be at least 2 characters long"
    },
    "bp_market_segment": {
      "type": "string",
      "title": "Bp Market Segment",
      "description": "Market segment must be at least 2 characters long"
    },
    "bp_target_ses_level": {
      "type": "string",
      "title": "Bp Target Ses Level",
      "description": "Target SES level must be at least 2 characters long"
    },
    "bp_target_age_group": {
      "type": "string",
      "title": "Bp Target Age Group",
      "description": "Target age group must be at least 2 characters long"
    },
    "bp_competitor_brands": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Bp Competitor Brands",
      "description": "At least one competitor brand must be provided"
    },
    "bp_complementary_brands": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Bp Complementary Brands",
      "description": "At least one complementary brand must be provided"
    },
    "bp_company_role": {
      "type": "string",
      "title": "Bp Company Role",
      "description": "Company role must be at least 2 characters long"
    },
    "bp_full_name": {
      "type": "string",
      "title": "Bp Full Name",
      "description": "Full name must be at least 2 characters long"
    },
    "bp_phone_number": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Phone Number",
      "description": "Invalid phone number format"
    },
    "bp_state": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp State",
      "description": "State must be at least 2 characters long"
    },
    "bp_customer_reach_modes": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Customer Reach Modes",
      "description": "Customer reach modes must be at least 2 characters long"
    },
    "bp_reach_mode_ranking": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Reach Mode Ranking",
      "description": "Reach mode ranking as string"
    },
    "bp_time_of_day_ranking": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Time Of Day Ranking",
      "description": "Time of day ranking as string"
    },
    "language_preference": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 10
        },
        {
          "type": "null"
        }
      ],
      "title": "Language Preference",
      "description": "Language preference must be at most 10 characters"
    }
  },
  "type": "object",
  "required": [
    "bp_company_name",
    "bp_user_type",
    "bp_category",
    "bp_product",
    "bp_market_segment",
    "bp_target_ses_level",
    "bp_target_age_group",
    "bp_competitor_brands",
    "bp_complementary_brands",
    "bp_company_role",
    "bp_full_name"
  ],
  "title": "QuestionnaireRequest",
  "description": "Schema for creating/updating user questionnaire"
}
```

### `PUT /user/questionare/`
- **Constant:** `QUESTIONNAIRE`
- **Usage:** [`pages/questionnaire/_services/questionnaire.ts`](../src/pages/questionnaire/_services/questionnaire.ts)
- **Summary:** Update Questionnaire
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "bp_brand_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Brand Name",
      "description": "Brand name must be at least 2 characters long"
    },
    "bp_company_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Company Name",
      "description": "Company name must be at least 2 characters long"
    },
    "bp_user_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp User Type",
      "description": "User type must be at least 2 characters long"
    },
    "bp_category": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Category",
      "description": "Category must be at least 2 characters long"
    },
    "bp_product": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Product",
      "description": "Product must be at least 2 characters long"
    },
    "bp_market_segment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Market Segment",
      "description": "Market segment must be at least 2 characters long"
    },
    "bp_target_ses_level": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Target Ses Level",
      "description": "Target SES level must be at least 2 characters long"
    },
    "bp_target_age_group": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Target Age Group",
      "description": "Target age group must be at least 2 characters long"
    },
    "bp_competitor_brands": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Competitor Brands",
      "description": "List of competitor brands (can be empty)"
    },
    "bp_complementary_brands": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Complementary Brands",
      "description": "List of complementary brands (can be empty)"
    },
    "bp_company_role": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Company Role",
      "description": "Company role must be at least 2 characters long"
    },
    "bp_full_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Full Name",
      "description": "Full name must be at least 2 characters long"
    },
    "bp_phone_number": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Phone Number",
      "description": "Invalid phone number format"
    },
    "language_preference": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 10
        },
        {
          "type": "null"
        }
      ],
      "title": "Language Preference",
      "description": "Language preference must be at most 10 characters"
    },
    "bp_state": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp State",
      "description": "State must be at least 2 characters long"
    },
    "bp_customer_reach_modes": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Customer Reach Modes",
      "description": "Customer reach modes must be at least 2 characters long"
    },
    "bp_spending_categories": {
      "anyOf": [
        {},
        {
          "type": "null"
        }
      ],
      "title": "Bp Spending Categories",
      "description": "Spending hierarchy categories as JSON"
    },
    "bp_reach_mode_ranking": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Reach Mode Ranking",
      "description": "Reach mode ranking as string"
    },
    "bp_time_of_day_ranking": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Bp Time Of Day Ranking",
      "description": "Time of day ranking as string"
    }
  },
  "type": "object",
  "title": "QuestionnaireUpdateRequest",
  "description": "Schema for updating user questionnaire (all fields optional)"
}
```

---

## Properties & market

### `POST /property`
- **Constant:** `PROPERTIES`
- **Usage:** [`services/properties.ts`](../src/services/properties.ts) — lookup by lat/lng
- **Summary:** Search Properties
- **Content-Type:** `application/json`
- **Body required:** False

**Payload schema:**
```json
{
  "properties": {
    "fid": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Fid",
      "description": "Property FID"
    },
    "lat": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Lng",
      "description": "Longitude"
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "mexico"
    },
    "show_all_keys": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "type": "null"
        }
      ],
      "title": "Show All Keys",
      "description": "Show all keys in response",
      "default": true
    },
    "availability": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Availability"
    },
    "property_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Property Type"
    },
    "plot_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Plot Min"
    },
    "plot_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Plot Max"
    },
    "construction_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Construction Min"
    },
    "construction_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Construction Max"
    },
    "geometry": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Geometry"
    },
    "price_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Price Type"
    },
    "price_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Price Min"
    },
    "price_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Price Max"
    },
    "city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "City"
    },
    "id_municipality": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Id Municipality"
    },
    "operation_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Operation Type"
    },
    "dimension_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Dimension Min"
    },
    "dimension_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Dimension Max"
    },
    "property": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Property"
    },
    "zoning": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Zoning"
    },
    "demographics": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Demographics"
    },
    "points_of_interest": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Points Of Interest"
    }
  },
  "type": "object",
  "title": "PropertySearchRequest",
  "description": "Schema for property search with filters"
}
```

### `GET /property/marketinfo`
- **Usage:** [`pages/[city]/[reportId]/_services/propertyMarket.ts`](../src/pages/[city]/[reportId]/_services/propertyMarket.ts)
- **Summary:** Get Market Info

**Query parameters:**
```json
{
  "spot2_id": {
    "type": "string | null",
    "required": false,
    "description": "Spot2 ID"
  },
  "inmuebles24_id": {
    "type": "string | null",
    "required": false,
    "description": "Inmuebles24 ID"
  },
  "propiedades_id": {
    "type": "string | null",
    "required": false,
    "description": "Propiedades ID"
  },
  "config_city": {
    "type": "string | null",
    "required": false,
    "description": "Configuration city",
    "default": "mexico"
  }
}
```

### `GET /property/traffic`
- **Constant:** `PROPERTY_TRAFFIC_INFO`
- **Usage:** [`pages/[city]/[reportId]/_services/trafficInfo.ts`](../src/pages/[city]/[reportId]/_services/trafficInfo.ts)
- **Note:** api.txt lists GET; staging requires POST with JSON body
- **Summary:** Get Property Traffic
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "fid": {
      "type": "integer",
      "title": "Fid",
      "description": "Property FID"
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "mexico"
    }
  },
  "type": "object",
  "required": [
    "fid"
  ],
  "title": "PropertyTrafficRequest",
  "description": "Schema for property traffic request"
}
```

### `POST /property/requestinfo`
- **Constant:** `REQUEST_INFO`
- **Usage:** [`services/requestInfo.ts`](../src/services/requestInfo.ts)
- **Summary:** Update Request Info
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "fid": {
      "type": "integer",
      "title": "Fid",
      "description": "Property FID"
    },
    "request_status": {
      "type": "integer",
      "title": "Request Status",
      "description": "Request status"
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "mexico"
    }
  },
  "type": "object",
  "required": [
    "fid",
    "request_status"
  ],
  "title": "UpdateRequestInfoRequest",
  "description": "Schema for updating request info"
}
```

### `GET /property/requested`
- **Constant:** `REQESTED_PROPERTIES`
- **Usage:** [`services/requestedProperties.ts`](../src/services/requestedProperties.ts)
- **Summary:** Get Requested Properties

**Query parameters:**
```json
{
  "config_city": {
    "type": "string",
    "required": false,
    "description": "City configuration",
    "default": "mexico"
  }
}
```

### `GET /property/userproperty`
- **Constant:** `USER_PROPERTY`
- **Usage:** [`services/getUserProperties.ts`](../src/services/getUserProperties.ts)
- **Summary:** Get User Properties
- **Content-Type:** `application/json`
- **Body required:** False

**Payload schema:**
```json
{
  "properties": {
    "fid": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Fid",
      "description": "Property FID"
    },
    "prop_status": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Prop Status",
      "description": "Property status"
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "mexico"
    }
  },
  "type": "object",
  "title": "UserPropertyRequest",
  "description": "Schema for user property operations"
}
```

**Query parameters:**
```json
{
  "fid": {
    "type": "integer | null",
    "required": false,
    "description": "Property FID"
  },
  "prop_status": {
    "type": "string | null",
    "required": false,
    "description": "Property status"
  },
  "config_city": {
    "type": "string | null",
    "required": false,
    "description": "City configuration",
    "default": "mexico"
  }
}
```

### `PUT /property/userproperty`
- **Constant:** `USER_PROPERTY`
- **Usage:** [`services/shortlistProperty.ts`](../src/services/shortlistProperty.ts)
- **Summary:** Get User Properties
- **Content-Type:** `application/json`
- **Body required:** False

**Payload schema:**
```json
{
  "properties": {
    "fid": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Fid",
      "description": "Property FID"
    },
    "prop_status": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Prop Status",
      "description": "Property status"
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "mexico"
    }
  },
  "type": "object",
  "title": "UserPropertyRequest",
  "description": "Schema for user property operations"
}
```

**Query parameters:**
```json
{
  "fid": {
    "type": "integer | null",
    "required": false,
    "description": "Property FID"
  },
  "prop_status": {
    "type": "string | null",
    "required": false,
    "description": "Property status"
  },
  "config_city": {
    "type": "string | null",
    "required": false,
    "description": "City configuration",
    "default": "mexico"
  }
}
```

### `GET /property/commercial-growth`
- **Constant:** `COMMERCIAL_GROWTH`
- **Usage:** [`pages/[city]/[reportId]/_services/commercialGrowth.ts`](../src/pages/[city]/[reportId]/_services/commercialGrowth.ts)
- **Status:** NOT FOUND in staging OpenAPI

### `POST /property/save`
- **Constant:** `PORTFOLIO_SAVE`
- **Usage:** [`map/.../portfolioFiles.ts`](../src/pages/[city]/map/_components/portfolio/_services/portfolioFiles.ts)
- **Summary:** Save Property To Folder
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "fid": {
      "type": "integer",
      "title": "Fid",
      "description": "Property FID"
    },
    "folder_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Folder Id",
      "description": "Folder ID"
    },
    "folder_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Folder Name",
      "description": "Folder name"
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration (optional, defaults to 'mexico' if property doesn't exist)"
    },
    "lat": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Lat",
      "description": "Latitude"
    },
    "long": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Long",
      "description": "Longitude"
    },
    "notes": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Notes",
      "description": "Notes"
    },
    "description": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Description",
      "description": "Folder description"
    }
  },
  "type": "object",
  "required": [
    "fid"
  ],
  "title": "SavePropertyRequest",
  "description": "Schema for saving property to folder"
}
```

### `DELETE /property/remove`
- **Constant:** `PORTFOLIO_REMOVE`
- **Usage:** Remove property from folder
- **Summary:** Remove Property From Folder
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "folder_id": {
      "type": "integer",
      "title": "Folder Id",
      "description": "Folder ID"
    },
    "id": {
      "type": "integer",
      "title": "Id",
      "description": "Item ID (primary key for property, location, or analysis)"
    }
  },
  "type": "object",
  "required": [
    "folder_id",
    "id"
  ],
  "title": "RemovePropertyRequest",
  "description": "Schema for removing property/location/analysis from folder"
}
```

### `GET /layers/property-layer`
- **Constant:** `PROPERTY_LAYER`
- **Usage:** [`services/properties.ts`](../src/services/properties.ts)
- **Summary:** Get Property Layer

**Query parameters:**
```json
{
  "config_city": {
    "type": "string | null",
    "required": false,
    "description": "City configuration",
    "default": "mexico"
  }
}
```

### `GET /market/propertytypes`
- **Constant:** `PROPERTY_TYPE`
- **Usage:** [`services/getPropertyType.ts`](../src/services/getPropertyType.ts)
- **Summary:** Get Property Types

**Query parameters:**
```json
{
  "config_city": {
    "type": "string | null",
    "required": false,
    "description": "",
    "default": "mexico"
  }
}
```

### `POST /market/listing/filter`
- **Constant:** `MARKET_LISTINGS`
- **Usage:** [`modules/marketSearch/_services/getMarketListings.ts`](../src/modules/marketSearch/_services/getMarketListings.ts)
- **Summary:** Market Listing Filter
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "City",
      "description": "City",
      "default": "mexico"
    },
    "municipality_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Municipality Id",
      "description": "Municipality ID"
    },
    "polygon": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "items": {
              "type": "number"
            },
            "type": "array"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Polygon",
      "description": "Polygon, either as a WKT string or list of [lat, lng] lists"
    },
    "page": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 1.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Page",
      "description": "Page number (starts from 1)",
      "default": 1
    },
    "page_size": {
      "anyOf": [
        {
          "type": "integer",
          "maximum": 1000.0,
          "minimum": 1.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Page Size",
      "description": "Page size (max 1000)",
      "default": 50
    },
    "keywords": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Keywords",
      "description": "Search keywords in title and description"
    },
    "price_min": {
      "anyOf": [
        {
          "type": "number",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Price Min",
      "description": "Minimum price (rent_price_clean or buy_price_clean)"
    },
    "price_max": {
      "anyOf": [
        {
          "type": "number",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Price Max",
      "description": "Maximum price (rent_price_clean or buy_price_clean)"
    },
    "size_min": {
      "anyOf": [
        {
          "type": "number",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Size Min",
      "description": "Minimum size in m\u00b2 (total_area_clean)"
    },
    "size_max": {
      "anyOf": [
        {
          "type": "number",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Size Max",
      "description": "Maximum size in m\u00b2 (total_area_clean)"
    },
    "operation_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Operation Type",
      "description": "Operation type: 'Renta' or 'Venta'"
    },
    "property_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Property Type",
      "description": "Property type filter (e.g., 'Local', 'Oficina')"
    },
    "date_listed": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Date Listed",
      "description": "Date listed filter: '3_days', 'week', '30_days', or '45_days'"
    }
  },
  "type": "object",
  "title": "MarketListingFilterRequest",
  "description": "Schema for market listing filter request - unified for both simple and filtered queries"
}
```

---

## POIs, brands & spending

### `GET /searchbrands`
- **Constant:** `SEARCH_BRANDS`
- **Usage:** [`pages/questionnaire/_services/getBrands.ts`](../src/pages/questionnaire/_services/getBrands.ts)
- **Summary:** Search Brands

**Query parameters:**
```json
{
  "brand_name": {
    "type": "string | null",
    "required": false,
    "description": ""
  },
  "chain_id": {
    "type": "string | null",
    "required": false,
    "description": ""
  },
  "business_category": {
    "type": "string | null",
    "required": false,
    "description": ""
  },
  "config_city": {
    "type": "string | null",
    "required": false,
    "description": "",
    "default": "mexico"
  }
}
```

### `POST /brands`
- **Constant:** `BRANDS`
- **Usage:** [`pages/[city]/[reportId]/_services/brands.ts`](../src/pages/[city]/[reportId]/_services/brands.ts)
- **Summary:** Get Brands
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 1000
    },
    "lat": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Lng",
      "description": "Longitude"
    },
    "category": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Category",
      "description": "Category filter"
    },
    "subcategories": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Subcategories",
      "description": "Subcategories filter"
    },
    "subsubcategories": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Subsubcategories",
      "description": "Sub-subcategories filter"
    },
    "brand_names": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Brand Names",
      "description": "Brand names filter"
    },
    "business_category": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Business Category",
      "description": "Business category filter"
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "mexico"
    },
    "business_names": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Business Names",
      "description": "Business names filter"
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, will be used directly instead of calculating from radius."
    },
    "rating_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Rating Min",
      "description": "Minimum rating (0-5 stars)"
    },
    "rating_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Rating Max",
      "description": "Maximum rating (0-5 stars)"
    },
    "popularity_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Popularity Min",
      "description": "Minimum popularity score"
    },
    "popularity_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Popularity Max",
      "description": "Maximum popularity score"
    },
    "operating_status": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Operating Status",
      "description": "Operating status filter: 'Open' or 'Closed'"
    },
    "data_status": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Data Status",
      "description": "Data status filter: 'Active' or 'Inactive' (maps to operating status)"
    },
    "date_opened": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Date Opened",
      "description": "Date opened (YYYY-MM-DD format)"
    },
    "date_closed": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Date Closed",
      "description": "Date closed (YYYY-MM-DD format)"
    }
  },
  "type": "object",
  "title": "BrandsRequest",
  "description": "Schema for brands request"
}
```

### `GET /pois/business_categories`
- **Constant:** `GET_BUSINESS_CATEGORIES`
- **Usage:** [`components/PoiModal/_services/getBusinessCategories.ts`](../src/components/PoiModal/_services/getBusinessCategories.ts)
- **Note:** api.txt lists GET; staging requires POST with JSON body
- **Summary:** Get Business Categories
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "category": {
      "type": "string",
      "title": "Category",
      "description": "Category"
    },
    "subcategories": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Subcategories",
      "description": "Subcategories"
    },
    "subsubcategories": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Subsubcategories",
      "description": "Subsubcategories"
    },
    "city": {
      "type": "string",
      "title": "City",
      "description": "City configuration",
      "default": "mexico"
    }
  },
  "type": "object",
  "required": [
    "category"
  ],
  "title": "BusinessCategoriesRequest",
  "description": "Schema for business categories request"
}
```

### `GET /pois/hierarchy`
- **Constant:** `POI_HIERARCHY`
- **Usage:** [`services/getPoiHierarchy.ts`](../src/services/getPoiHierarchy.ts)
- **Summary:** Get Pois Hierarchy

**Query parameters:**
```json
{
  "config_city": {
    "type": "string | null",
    "required": false,
    "description": "",
    "default": "mexico"
  }
}
```

### `GET /pois/attractor_business_map`
- **Constant:** `ATRRACTORS`
- **Usage:** [`pages/questionnaire/_services/getAttractors.ts`](../src/pages/questionnaire/_services/getAttractors.ts)
- **Summary:** Get Attractor Business Map

**Query parameters:**
```json
{
  "setting_name": {
    "type": "string",
    "required": true,
    "description": ""
  }
}
```

### `GET /spending/hierarchy`
- **Constant:** `SPENDING_HIERARCHY`
- **Usage:** [`components/SpendingModal/_services/getSpendingHierarchy.ts`](../src/components/SpendingModal/_services/getSpendingHierarchy.ts)
- **Summary:** Get Spending Hierarchy

**Query parameters:**
```json
{
  "search": {
    "type": "string | null",
    "required": false,
    "description": "Search term to filter hierarchy"
  },
  "division_code": {
    "type": "string | null",
    "required": false,
    "description": "Filter by division code"
  },
  "group_code": {
    "type": "string | null",
    "required": false,
    "description": "Filter by group code (requires division_code)"
  },
  "class_code": {
    "type": "string | null",
    "required": false,
    "description": "Filter by class code (requires division_code and group_code)"
  }
}
```

---

## Portfolio

### `GET /portfolio/folders/list`
- **Constant:** `PORTFOLIO_FOLDERS`
- **Usage:** List folders
- **Summary:** Get Folder List
- **Payload:** none

### `GET /portfolio/folders/`
- **Constant:** `PORTFOLIO_FOLDERS_RECENT`
- **Usage:** Recent folders
- **Summary:** Get Folder Details

**Query parameters:**
```json
{
  "folder_id": {
    "type": "integer | null",
    "required": false,
    "description": ""
  }
}
```

### `POST /portfolio/folders/create`
- **Constant:** `PORTFOLIO_FOLDER_CREATE`
- **Usage:** Create folder
- **Summary:** Create Folder
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "name": {
      "type": "string",
      "title": "Name"
    },
    "description": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Description"
    },
    "color": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Color"
    },
    "status": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Status",
      "default": "active"
    },
    "notes": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Notes"
    },
    "attachment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Attachment"
    }
  },
  "type": "object",
  "required": [
    "name"
  ],
  "title": "FolderCreate"
}
```

### `GET /portfolio/folders/{folder_id}`
- **Constant:** `PORTFOLIO_FOLDER_DETAIL`
- **Usage:** Folder items
- **Summary:** Get Folder Details

**Path parameters:**
```json
{
  "folder_id": {
    "type": "integer | null",
    "required": true,
    "description": ""
  }
}
```

### `PUT /portfolio/folders/{folder_id}`
- **Constant:** `PORTFOLIO_FOLDER_DETAIL`
- **Usage:** Update folder metadata (`?tag=folder`)
- **Summary:** Update Folder
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Name"
    },
    "description": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Description"
    },
    "address": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Address"
    },
    "color": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Color"
    },
    "status": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Status"
    },
    "notes": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Notes"
    },
    "attachment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Attachment"
    },
    "type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Type"
    },
    "value": {
      "anyOf": [
        {
          "items": {},
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Value"
    },
    "id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Id"
    }
  },
  "type": "object",
  "title": "FolderUpdate"
}
```

**Path parameters:**
```json
{
  "folder_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

**Query parameters:**
```json
{
  "tag": {
    "type": "string | null",
    "required": false,
    "description": "Update type: 'folder', 'analysis', 'property', 'location', or 'attachment'"
  },
  "id": {
    "type": "integer | null",
    "required": false,
    "description": "Item ID (location/property/analysis) - used when tag is provided"
  }
}
```

### `DELETE /portfolio/folders/{folder_id}`
- **Constant:** `PORTFOLIO_FOLDER_DETAIL`
- **Usage:** Delete folder
- **Summary:** Delete Folder

**Path parameters:**
```json
{
  "folder_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

### `POST /portfolio/folders/{folder_id}/property`
- **Constant:** `PORTFOLIO_FOLDER_ADD_PROPERTY`
- **Usage:** Add property
- **Summary:** Add Property To Folder
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "property_id": {
      "type": "integer",
      "title": "Property Id"
    },
    "name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Name"
    },
    "description": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Description"
    }
  },
  "type": "object",
  "required": [
    "property_id"
  ],
  "title": "PropertyAdd"
}
```

**Path parameters:**
```json
{
  "folder_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

### `POST /portfolio/folders/{folder_id}/analysis`
- **Constant:** `PORTFOLIO_ADD_ANALYSIS`
- **Usage:** Save analysis
- **Summary:** Add Analysis To Folder
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "folder_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Folder Id"
    },
    "user_location": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "items": {
            "additionalProperties": true,
            "type": "object"
          },
          "type": "array"
        }
      ],
      "title": "User Location"
    },
    "name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Name"
    },
    "scopes": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "items": {},
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Scopes"
    },
    "scope_types": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Scope Types"
    }
  },
  "type": "object",
  "required": [
    "user_location"
  ],
  "title": "AnalysisCreate"
}
```

**Path parameters:**
```json
{
  "folder_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

### `POST /portfolio/folders/transfer`
- **Constant:** `PORTFOLIO_FOLDER_TRANSFER`
- **Usage:** Transfer between folders
- **Summary:** Transfer Folder Data
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "target_folder_id": {
      "type": "integer",
      "title": "Target Folder Id"
    },
    "property_ids": {
      "items": {
        "type": "integer"
      },
      "type": "array",
      "title": "Property Ids",
      "default": []
    },
    "item_ids": {
      "items": {
        "type": "integer"
      },
      "type": "array",
      "title": "Item Ids",
      "default": []
    },
    "analysis_ids": {
      "items": {
        "type": "integer"
      },
      "type": "array",
      "title": "Analysis Ids",
      "default": []
    }
  },
  "type": "object",
  "required": [
    "target_folder_id"
  ],
  "title": "FolderTransferRequest",
  "description": "Schema for transferring selected items to another folder."
}
```

### `POST /portfolio/location`
- **Constant:** `PORTFOLIO_LOCATION`
- **Usage:** Add single location
- **Summary:** Add User Location
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "folder_id": {
      "type": "integer",
      "title": "Folder Id"
    },
    "lat": {
      "type": "number",
      "title": "Lat"
    },
    "lng": {
      "type": "number",
      "title": "Lng"
    },
    "notes": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Notes"
    },
    "description": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Description"
    },
    "extra_info": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Extra Info"
    },
    "status": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Status",
      "default": "active"
    },
    "name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Name"
    },
    "address": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Address"
    },
    "type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Type"
    },
    "value": {
      "anyOf": [
        {
          "items": {},
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Value"
    }
  },
  "type": "object",
  "required": [
    "folder_id",
    "lat",
    "lng"
  ],
  "title": "UserLocationCreate",
  "description": "Schema for creating a single user location."
}
```

### `PUT /portfolio/location`
- **Constant:** `PORTOFOLIO_LOCATION`
- **Usage:** Bulk table edits (typo constant, same path)
- **Summary:** Update User Location Bulk
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "folder_id": {
      "type": "integer",
      "title": "Folder Id"
    },
    "edit_items": {
      "additionalProperties": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "object",
      "title": "Edit Items",
      "description": "Location IDs as keys (strings), update fields as values"
    }
  },
  "additionalProperties": true,
  "type": "object",
  "required": [
    "folder_id",
    "edit_items"
  ],
  "title": "UserLocationBulkUpdate",
  "description": "Schema for bulk updating multiple user locations."
}
```

### `POST /portfolio/upload-csv`
- **Constant:** `PORTFOLIO_UPLOAD_CSV`
- **Usage:** CSV upload
- **Summary:** Upload User Locations From Csv
- **Content-Type:** `multipart/form-data`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "file": {
      "type": "string",
      "format": "binary",
      "title": "File"
    },
    "folder_id": {
      "type": "integer",
      "title": "Folder Id"
    },
    "column_mappings": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Column Mappings"
    }
  },
  "type": "object",
  "required": [
    "file",
    "folder_id"
  ],
  "title": "Body_upload_user_locations_from_csv_portfolio_upload_csv_post"
}
```

### `POST /portfolio/attachments/validate-csv`
- **Constant:** `PORTFOLIO_VALIDATE_CSV`
- **Usage:** Validate CSV
- **Summary:** Validate Csv
- **Content-Type:** `multipart/form-data`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "file": {
      "type": "string",
      "format": "binary",
      "title": "File"
    }
  },
  "type": "object",
  "required": [
    "file"
  ],
  "title": "Body_validate_csv_portfolio_attachments_validate_csv_post"
}
```

### `POST /portfolio/attachments/property`
- **Constant:** `PORTFOLIO_ATTACHMENT_PROPERTY`
- **Usage:** Attach property
- **Summary:** Add Property Attachment
- **Content-Type:** `multipart/form-data`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "files": {
      "items": {
        "type": "string",
        "format": "binary"
      },
      "type": "array",
      "title": "Files"
    },
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "folder_id": {
      "type": "integer",
      "title": "Folder Id"
    }
  },
  "type": "object",
  "required": [
    "files",
    "id",
    "folder_id"
  ],
  "title": "Body_add_property_attachment_portfolio_attachments_property_post"
}
```

### `DELETE /portfolio/attachments/{attachment_id}`
- **Constant:** `PORTFOLIO_ATTACHMENT_DELETE`
- **Usage:** Remove attachment
- **Summary:** Delete Property Attachment

**Path parameters:**
```json
{
  "attachment_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

**Query parameters:**
```json
{
  "id": {
    "type": "integer | null",
    "required": false,
    "description": "Item ID (property/location/analysis)"
  },
  "folder_id": {
    "type": "integer | null",
    "required": false,
    "description": "Folder ID (optional)"
  }
}
```

### `GET /portfolio/schema/{folder_id}`
- **Constant:** `TABLE_SCHEMAS`
- **Usage:** Table schema
- **Summary:** Get User Location Schema

**Path parameters:**
```json
{
  "folder_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

### `POST /portfolio/schema/custom-column`
- **Constant:** `CREATE_COLUMN`
- **Usage:** Create custom column
- **Summary:** Save Custom Column
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "items": {
    "properties": {
      "cps_name": {
        "type": "string",
        "title": "Cps Name"
      },
      "cps_type": {
        "type": "string",
        "title": "Cps Type"
      },
      "cps_folder_id": {
        "type": "integer",
        "title": "Cps Folder Id"
      },
      "cps_config": {
        "anyOf": [
          {
            "additionalProperties": true,
            "type": "object"
          },
          {
            "type": "null"
          }
        ],
        "title": "Cps Config"
      },
      "cps_location": {
        "anyOf": [
          {
            "type": "integer"
          },
          {
            "type": "null"
          }
        ],
        "title": "Cps Location"
      }
    },
    "type": "object",
    "required": [
      "cps_name",
      "cps_type",
      "cps_folder_id"
    ],
    "title": "CustomColumnCreate",
    "description": "Schema for creating a custom column."
  },
  "type": "array",
  "title": "Column Data"
}
```

### `PUT /portfolio/schema/custom-column/{id}`
- **Constant:** `CREATE_COLUMN`
- **Usage:** Update custom column
- **OpenAPI path:** `/portfolio/schema/custom-column/{column_id}`
- **Summary:** Update Custom Column
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "cps_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Cps Name"
    },
    "cps_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Cps Type"
    },
    "cps_config": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Cps Config"
    },
    "cps_location": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Cps Location"
    }
  },
  "type": "object",
  "title": "CustomColumnUpdateRequest",
  "description": "Schema for updating a custom column (name, type, or both)."
}
```

**Path parameters:**
```json
{
  "column_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

**Query parameters:**
```json
{
  "folder_id": {
    "type": "integer | null",
    "required": false,
    "description": "Optional folder ID for validation"
  }
}
```

### `DELETE /portfolio/schema/custom-column/{id}`
- **Constant:** `CREATE_COLUMN`
- **Usage:** Delete custom column
- **OpenAPI path:** `/portfolio/schema/custom-column/{column_id}`
- **Summary:** Delete Custom Column

**Path parameters:**
```json
{
  "column_id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

**Query parameters:**
```json
{
  "folder_id": {
    "type": "integer | null",
    "required": false,
    "description": "Optional folder ID for validation"
  }
}
```

---

## Area analysis

### `POST /area-analysis/traffic-summary`
- **Constant:** `TRAFFIC_SUMMARY`
- **Usage:** [`modules/areaSearch/_services/trafficService.ts`](../src/modules/areaSearch/_services/trafficService.ts)
- **Summary:** Get Area Summary
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "lat": {
      "type": "number",
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "type": "number",
      "title": "Lng",
      "description": "Longitude"
    },
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 2000
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "queretaro"
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, will be used directly instead of calculating from radius."
    },
    "geometry_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Geometry Id",
      "description": "objectid from dim_mexico_geometries. If provided, the geometry's WKT will be resolved and used as the catchment."
    },
    "categories": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Categories",
      "description": "Optional list of clave values to filter spending data. If provided, calculations will be based only on these categories."
    }
  },
  "type": "object",
  "required": [
    "lat",
    "lng"
  ],
  "title": "AreaAnalysisRequest",
  "description": "Schema for area analysis requests (traffic-summary, traffic-patterns, demographics, weekly-traffic, poi-hierarchy)"
}
```

### `POST /area-analysis/traffic-patterns`
- **Constant:** `TRAFFIC_PATTERNS`
- **Usage:** Traffic patterns
- **Summary:** Get Traffic Patterns
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "lat": {
      "type": "number",
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "type": "number",
      "title": "Lng",
      "description": "Longitude"
    },
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 2000
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "queretaro"
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, will be used directly instead of calculating from radius."
    },
    "geometry_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Geometry Id",
      "description": "objectid from dim_mexico_geometries. If provided, the geometry's WKT will be resolved and used as the catchment."
    },
    "categories": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Categories",
      "description": "Optional list of clave values to filter spending data. If provided, calculations will be based only on these categories."
    }
  },
  "type": "object",
  "required": [
    "lat",
    "lng"
  ],
  "title": "AreaAnalysisRequest",
  "description": "Schema for area analysis requests (traffic-summary, traffic-patterns, demographics, weekly-traffic, poi-hierarchy)"
}
```

### `POST /area-analysis/poisdata`
- **Constant:** `POI_DATA`
- **Usage:** [`modules/areaSearch/_services/poiService.ts`](../src/modules/areaSearch/_services/poiService.ts)
- **Summary:** Get Pois Data
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "lat": {
      "type": "number",
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "type": "number",
      "title": "Lng",
      "description": "Longitude"
    },
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 2000
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "queretaro"
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, will be used directly instead of calculating from radius."
    },
    "geometry_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Geometry Id",
      "description": "objectid from dim_mexico_geometries. If provided, the geometry's WKT will be resolved and used as the catchment."
    },
    "categories": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Categories",
      "description": "Optional list of clave values to filter spending data. If provided, calculations will be based only on these categories."
    }
  },
  "type": "object",
  "required": [
    "lat",
    "lng"
  ],
  "title": "AreaAnalysisRequest",
  "description": "Schema for area analysis requests (traffic-summary, traffic-patterns, demographics, weekly-traffic, poi-hierarchy)"
}
```

### `POST /area-analysis/pois-bucket-distribution`
- **Constant:** `POI_BUCKET_DISTRIBUTION`
- **Usage:** [`modules/areaSearch/_services/poiBucketDistribution.ts`](../src/modules/areaSearch/_services/poiBucketDistribution.ts)
- **Summary:** Get Pois Bucket Distribution
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "lat": {
      "type": "number",
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "type": "number",
      "title": "Lng",
      "description": "Longitude"
    },
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 2000
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "queretaro"
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, will be used directly instead of calculating from radius."
    },
    "geometry_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Geometry Id",
      "description": "objectid from dim_mexico_geometries. If provided, the geometry's WKT will be resolved and used as the catchment."
    },
    "categories": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Categories",
      "description": "Optional list of clave values to filter spending data. If provided, calculations will be based only on these categories."
    }
  },
  "type": "object",
  "required": [
    "lat",
    "lng"
  ],
  "title": "AreaAnalysisRequest",
  "description": "Schema for area analysis requests (traffic-summary, traffic-patterns, demographics, weekly-traffic, poi-hierarchy)"
}
```

### `POST /area-analysis/demographics`
- **Constant:** `DEMOGRAPHICS_ANALYSIS`
- **Usage:** [`modules/areaSearch/_services/demographicService.ts`](../src/modules/areaSearch/_services/demographicService.ts)
- **Summary:** Get Area Demographics
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "lat": {
      "type": "number",
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "type": "number",
      "title": "Lng",
      "description": "Longitude"
    },
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 2000
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "queretaro"
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, will be used directly instead of calculating from radius."
    },
    "geometry_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Geometry Id",
      "description": "objectid from dim_mexico_geometries. If provided, the geometry's WKT will be resolved and used as the catchment."
    },
    "categories": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Categories",
      "description": "Optional list of clave values to filter spending data. If provided, calculations will be based only on these categories."
    }
  },
  "type": "object",
  "required": [
    "lat",
    "lng"
  ],
  "title": "AreaAnalysisRequest",
  "description": "Schema for area analysis requests (traffic-summary, traffic-patterns, demographics, weekly-traffic, poi-hierarchy)"
}
```

### `POST /area-analysis/spending-info`
- **Constant:** `SPENDING_INFO`
- **Usage:** [`modules/areaSearch/_services/householdSpendingService.ts`](../src/modules/areaSearch/_services/householdSpendingService.ts)
- **Summary:** Get Spending Info
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "lat": {
      "type": "number",
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "type": "number",
      "title": "Lng",
      "description": "Longitude"
    },
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 2000
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "queretaro"
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, will be used directly instead of calculating from radius."
    },
    "geometry_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Geometry Id",
      "description": "objectid from dim_mexico_geometries. If provided, the geometry's WKT will be resolved and used as the catchment."
    },
    "categories": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Categories",
      "description": "Optional list of clave values to filter spending data. If provided, calculations will be based only on these categories."
    }
  },
  "type": "object",
  "required": [
    "lat",
    "lng"
  ],
  "title": "AreaAnalysisRequest",
  "description": "Schema for area analysis requests (traffic-summary, traffic-patterns, demographics, weekly-traffic, poi-hierarchy)"
}
```

### `POST /area-analysis/index-scores-average`
- **Constant:** `SITE_SCORE`
- **Usage:** [`modules/areaSearch/_services/siteScoreService.ts`](../src/modules/areaSearch/_services/siteScoreService.ts)
- **Summary:** Get Index Scores Average
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "lat": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Lng",
      "description": "Longitude"
    },
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 2000
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, it is used instead of radius buffers."
    }
  },
  "type": "object",
  "title": "IndexScoresAreaRequest",
  "description": "Schema for index score area averaging by folder properties."
}
```

### `POST /area-analysis/export`
- **Constant:** `DOWNLOAD_XLSX`
- **Usage:** [`pages/[city]/[reportId]/_services/downloadXslx.ts`](../src/pages/[city]/[reportId]/_services/downloadXslx.ts)
- **Summary:** Export Area Analysis
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "lat": {
      "type": "number",
      "title": "Lat",
      "description": "Latitude"
    },
    "lng": {
      "type": "number",
      "title": "Lng",
      "description": "Longitude"
    },
    "radius": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Radius",
      "description": "Radius in meters",
      "default": 2000
    },
    "config_city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Config City",
      "description": "City configuration",
      "default": "queretaro"
    },
    "catchment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Catchment",
      "description": "Catchment polygon in WKT format. If provided, will be used directly instead of calculating from radius."
    },
    "geometry_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Geometry Id",
      "description": "objectid from dim_mexico_geometries. If provided, the geometry's WKT will be resolved and used as the catchment."
    },
    "categories": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Categories",
      "description": "Optional list of clave values to filter spending data. If provided, calculations will be based only on these categories."
    }
  },
  "type": "object",
  "required": [
    "lat",
    "lng"
  ],
  "title": "AreaAnalysisRequest",
  "description": "Schema for area analysis requests (traffic-summary, traffic-patterns, demographics, weekly-traffic, poi-hierarchy)"
}
```

---

## Layers & search

### `GET /layers/layer-config`
- **Constant:** `LAYER_CONFIG`
- **Usage:** [`modules/search/.../getSavedFilters.ts`](../src/modules/search/_components/layers/_services/getSavedFilters.ts)
- **Summary:** Get All Layer Configs
- **Payload:** none

### `POST /layers/layer-config`
- **Constant:** `LAYER_CONFIG`
- **Usage:** Save filters
- **Summary:** Save Layer Config Post
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "name": {
      "type": "string",
      "title": "Name",
      "description": "Name/identifier for this layer configuration"
    },
    "old_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Old Name",
      "description": "Previous name (for renaming existing configs via PUT)"
    },
    "viewport_state": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Viewport State",
      "description": "Map viewport state (zoom, center, bearing, pitch, style)"
    },
    "layer_configs": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Layer Configs",
      "description": "All layer configurations keyed by layerId"
    },
    "layer_order": {
      "anyOf": [
        {
          "items": {},
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Layer Order",
      "description": "Layer ordering (z-index/stacking order)"
    },
    "global_settings": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Global Settings",
      "description": "Global settings (traffic mode, POI dropdown, legend states, etc.)"
    }
  },
  "type": "object",
  "required": [
    "name"
  ],
  "title": "LayerConfigRequest",
  "description": "Schema for saving/updating layer configuration (UPSERT)"
}
```

### `PUT /layers/layer-config`
- **Constant:** `LAYER_CONFIG`
- **Usage:** Update filters
- **Summary:** Save Layer Config Put
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "name": {
      "type": "string",
      "title": "Name",
      "description": "Name/identifier for this layer configuration"
    },
    "old_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Old Name",
      "description": "Previous name (for renaming existing configs via PUT)"
    },
    "viewport_state": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Viewport State",
      "description": "Map viewport state (zoom, center, bearing, pitch, style)"
    },
    "layer_configs": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Layer Configs",
      "description": "All layer configurations keyed by layerId"
    },
    "layer_order": {
      "anyOf": [
        {
          "items": {},
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Layer Order",
      "description": "Layer ordering (z-index/stacking order)"
    },
    "global_settings": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Global Settings",
      "description": "Global settings (traffic mode, POI dropdown, legend states, etc.)"
    }
  },
  "type": "object",
  "required": [
    "name"
  ],
  "title": "LayerConfigRequest",
  "description": "Schema for saving/updating layer configuration (UPSERT)"
}
```

### `DELETE /layers/layer-config`
- **Constant:** `LAYER_CONFIG`
- **Usage:** Delete by `?name=`
- **Summary:** Delete Layer Config

**Query parameters:**
```json
{
  "name": {
    "type": "string",
    "required": true,
    "description": "Name of the layer configuration to delete"
  }
}
```

### `POST /layers/insert-polygon-data`
- **Constant:** `SAVE_POLYGON`
- **Usage:** [`modules/search/.../savePolygon.ts`](../src/modules/search/_components/layers/_services/savePolygon.ts)
- **Summary:** Insert Polygon Data
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "additionalProperties": true,
  "type": "object",
  "title": "Polygon Data"
}
```

### `POST /savesearch/`
- **Constant:** `SAVE_SEARCH`
- **Usage:** [`modules/search/_services/saveSearch.ts`](../src/modules/search/_services/saveSearch.ts)
- **Summary:** Create Saved Search
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "search_name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Search Name",
      "description": "Search name (optional, will be auto-generated if not provided)"
    },
    "search_query": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Search Query",
      "description": "Search query (optional, will be auto-generated if not provided)"
    },
    "search_value": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Search Value",
      "description": "Search value"
    },
    "search_response": {
      "anyOf": [
        {
          "additionalProperties": true,
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "title": "Search Response",
      "description": "Search response"
    },
    "city": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "City",
      "description": "City for the search"
    },
    "municipality": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Municipality",
      "description": "Municipality for the search"
    },
    "colonia": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Colonia",
      "description": "Colonia for the search"
    },
    "zip_code": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Zip Code",
      "description": "Zip code for the search"
    },
    "property_types": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        {
          "type": "null"
        }
      ],
      "title": "Property Types",
      "description": "Array of selected property types"
    },
    "availability": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Availability",
      "description": "Property availability status"
    },
    "plot_dimensions_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Plot Dimensions Min",
      "description": "Minimum plot area in m\u00b2"
    },
    "plot_dimensions_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Plot Dimensions Max",
      "description": "Maximum plot area in m\u00b2"
    },
    "construction_dimensions_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Construction Dimensions Min",
      "description": "Minimum construction area in m\u00b2"
    },
    "construction_dimensions_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Construction Dimensions Max",
      "description": "Maximum construction area in m\u00b2"
    },
    "price_min": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Price Min",
      "description": "Minimum price in MXN"
    },
    "price_max": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Price Max",
      "description": "Maximum price in MXN"
    },
    "transaction_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Transaction Type",
      "description": "Transaction type (Buy or Rent)"
    },
    "search_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Search Type",
      "description": "Type of search (Direct, Filter, Layer)"
    }
  },
  "type": "object",
  "title": "CreateSavedSearchRequest",
  "description": "Schema for creating a saved search"
}
```

### `GET /savesearch/`
- **Constant:** `SAVE_SEARCH`
- **Usage:** Load saved search
- **Summary:** Get Saved Searches

**Query parameters:**
```json
{
  "search_id": {
    "type": "integer | null",
    "required": false,
    "description": "Search ID to filter by"
  }
}
```

---

## Location & rules

### `GET /municipalities`
- **Constant:** `MUNICIPALITIES`
- **Usage:** [`modules/marketSearch/_services/getMuncipalities.ts`](../src/modules/marketSearch/_services/getMuncipalities.ts)
- **Summary:** Get Municipalities

**Query parameters:**
```json
{
  "city": {
    "type": "string | null",
    "required": false,
    "description": "City",
    "default": "mexico"
  }
}
```

### `POST /municipalities`
- **Constant:** `MUNICIPALITIES`
- **Usage:** [`services/getLocationNames.ts`](../src/services/getLocationNames.ts)
- **Status:** NOT FOUND in staging OpenAPI

### `POST /rules/evaluate`
- **Constant:** `FEATURE_AVAILIBILITY`
- **Usage:** [`services/getFeatureAvailibilty.ts`](../src/services/getFeatureAvailibilty.ts)
- **Summary:** Evaluate feature eligibility
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "feature_id": {
      "type": "string",
      "title": "Feature Id"
    },
    "context": {
      "additionalProperties": true,
      "type": "object",
      "title": "Context"
    }
  },
  "type": "object",
  "required": [
    "feature_id",
    "context"
  ],
  "title": "EvaluationRequest",
  "description": "Context data for evaluation."
}
```

### `GET /rules/{feature_id}`
- **Constant:** `FEATURE_RULES`
- **Usage:** Feature rules
- **Summary:** Get rules for a feature

**Path parameters:**
```json
{
  "feature_id": {
    "type": "string",
    "required": true,
    "description": ""
  }
}
```

### `GET /rules/cities`
- **Constant:** `CITIES`
- **Usage:** [`services/getCities.ts`](../src/services/getCities.ts)
- **Summary:** Get available cities
- **Payload:** none

---

## Cache, index & platform

### `GET /cache/get`
- **Constant:** `CACHE_GET`
- **Usage:** [`services/caching.ts`](../src/services/caching.ts)
- **Summary:** Get Cache

**Query parameters:**
```json
{
  "key": {
    "type": "string",
    "required": true,
    "description": ""
  }
}
```

### `POST /cache/set`
- **Constant:** `CACHE_SET`
- **Usage:** Report state, etc.
- **Summary:** Set Cache
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "key": {
      "type": "string",
      "minLength": 1,
      "title": "Key",
      "description": "Cache key"
    },
    "value": {
      "title": "Value",
      "description": "Value to cache (can be any JSON-serializable object)"
    },
    "ttl": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Ttl",
      "description": "Time-to-live in seconds",
      "default": 300
    }
  },
  "type": "object",
  "required": [
    "key",
    "value"
  ],
  "title": "CacheSetRequest",
  "description": "Schema for setting a cache entry"
}
```

### `GET /cache/del`
- **Constant:** `CACHE_DEL`
- **Usage:** Delete key
- **Summary:** Delete

**Query parameters:**
```json
{
  "key": {
    "type": "string",
    "required": true,
    "description": ""
  }
}
```

### `PUT /cache/update_ttl`
- **Constant:** `CACHE_UPDATE_TTL`
- **Usage:** Update TTL
- **Summary:** Update Ttl
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "key": {
      "type": "string",
      "minLength": 1,
      "title": "Key",
      "description": "Cache key"
    },
    "ttl": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Ttl",
      "description": "New time-to-live in seconds"
    }
  },
  "type": "object",
  "required": [
    "key",
    "ttl"
  ],
  "title": "CacheUpdateTTLRequest",
  "description": "Schema for updating the TTL of a cache entry"
}
```

### `GET /index/user-request`
- **Constant:** `USER_REQUEST`
- **Usage:** [`services/requestForService.ts`](../src/services/requestForService.ts)
- **Summary:** Get User Request
- **Payload:** none

### `POST /index/user-request`
- **Constant:** `USER_REQUEST`
- **Usage:** Create request
- **Summary:** User Request
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "site_score": {
      "type": "boolean",
      "title": "Site Score",
      "description": "Set true to request site score processing.",
      "default": false
    },
    "recommendation": {
      "type": "boolean",
      "title": "Recommendation",
      "description": "Set true to request recommendation processing.",
      "default": false
    },
    "folder_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Folder Id",
      "description": "Optional folder id associated with this request."
    },
    "requested_location": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Requested Location",
      "description": "Optional free-text location for the request (stored as TEXT)."
    },
    "name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Name",
      "description": "Optional name value for the request."
    }
  },
  "type": "object",
  "title": "RequestUserRequest"
}
```

### `DELETE /index/user-request/{id}`
- **Constant:** `USER_REQUEST`
- **Usage:** Delete request
- **Summary:** Delete User Request

**Path parameters:**
```json
{
  "id": {
    "type": "integer",
    "required": true,
    "description": ""
  }
}
```

### `PUT /index/user-request/parameter`
- **Constant:** `USER_REQUEST_UPDATE`
- **Usage:** Update request
- **Summary:** Update Request Parameter
- **Content-Type:** `application/json`
- **Body required:** True

**Payload schema:**
```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id",
      "description": "ID of the request to update."
    },
    "request_type": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Request Type",
      "description": "New request type (enum: request_type_enum)."
    },
    "is_fullfill_or_not": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "type": "null"
        }
      ],
      "title": "Is Fullfill Or Not",
      "description": "New fulfillment status."
    },
    "user_questionaries": {
      "anyOf": [
        {},
        {
          "type": "null"
        }
      ],
      "title": "User Questionaries",
      "description": "New questionnaires payload (stored as jsonb)."
    },
    "server_functions_to_run": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Server Functions To Run",
      "description": "New server functions to run."
    },
    "folder_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Folder Id",
      "description": "New folder id to set on the row."
    },
    "requested_location": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Requested Location",
      "description": "New requested location (TEXT). Omit to leave unchanged; empty string sets column to ''."
    },
    "name": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Name",
      "description": "New name value to set on the row."
    }
  },
  "type": "object",
  "required": [
    "id"
  ],
  "title": "UpdateRequestParameter"
}
```

### `GET /index/status`
- **Constant:** `INDEX_CALC_STATUS`
- **Usage:** [`services/getIndexCalcStatus.ts`](../src/services/getIndexCalcStatus.ts)
- **Summary:** Get Index Status
- **Payload:** none

### `GET /settings/name/{setting_name}`
- **Constant:** `PLATFORM_SETTINGS`
- **Usage:** [`services/platformSettings.ts`](../src/services/platformSettings.ts)
- **OpenAPI path:** `/settings/name/{name}`
- **Summary:** Get Global Setting By Name

**Path parameters:**
```json
{
  "name": {
    "type": "string",
    "required": true,
    "description": ""
  }
}
```

---

## Not found on staging

- `GET /property/commercial-growth`
- `POST /municipalities`