# ~/pgadmin/config_local.py

AUTHENTICATION_SOURCES = ['oauth2', 'internal']  # Optional: allow both OAuth2 and internal login

OAUTH2_CONFIG = [
    {
        'OAUTH2_NAME': 'keycloak',  # internal name
        'OAUTH2_DISPLAY_NAME': 'Login with Keycloak',
        'OAUTH2_CLIENT_ID': 'pgadmin',
        'OAUTH2_CLIENT_SECRET': 's6ZypQaX69B3obuIA1Q9QfWJameB2ZbG',
        'OAUTH2_TOKEN_URL': 'https://keycloak.sohaib.local/auth/realms/master/protocol/openid-connect/token',
        'OAUTH2_AUTHORIZATION_URL': 'https://keycloak.sohaib.local/auth/realms/master/protocol/openid-connect/auth',
        'OAUTH2_SERVER_METADATA_URL': 'https://keycloak.sohaib.local/auth/realms/master/.well-known/openid-configuration',
        'OAUTH2_API_BASE_URL': 'https://keycloak.sohaib.local',
        'OAUTH2_USERINFO_ENDPOINT': '/auth/realms/master/protocol/openid-connect/userinfo',
        'OAUTH2_SCOPE': 'openid email profile',
        'OAUTH2_USERNAME_CLAIM': 'email',
        'OAUTH2_ICON': 'fa-user',
        'OAUTH2_BUTTON_COLOR': '#0064a4',
        'OAUTH2_AUTO_CREATE_USER': True,
        'OAUTH2_SSL_CERT_VERIFICATION': False,  # if you have self-signed certs
        'OAUTH2_ADDITIONAL_CLAIMS': None,
        'OAUTH2_ADDITIONAL_CLAIMS': {
            'groups': ['/pgadmin-users']
        },
        'OAUTH2_LOGOUT_URL': None,
    }
]

MASTER_PASSWORD_REQUIRED = True  # Correct boolean config for master password
