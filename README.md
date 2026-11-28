# Kerberos KDC Authentication Demo

A simplified Python simulation of a Kerberos-inspired authentication system using a Key Distribution Center (KDC) and symmetric encryption.

This project demonstrates how authentication and service access can be managed through tickets and session keys without directly sharing user passwords with services.

## Features

- **Authentication Service (AS):** Authenticates users and issues a Ticket-Granting Ticket (TGT).
- **Ticket-Granting Service (TGS):** Validates the TGT and issues service tickets.
- **Service Authentication:** Simulates the validation of a ticket by a requested service.
- **Session Keys:** Generates temporary keys for communication and authentication.
- **Symmetric Encryption:** Uses Fernet for encryption and decryption of authentication data.

## Authentication Flow

The simulation follows three main stages inspired by the Kerberos protocol:

1. **AS-REQ / AS-REP:** The user authenticates and receives a Ticket-Granting Ticket (TGT).
2. **TGS-REQ / TGS-REP:** The TGT is used to request a service ticket.
3. **AP-REQ / AP-REP:** The service ticket is validated and access is granted.

## Technologies

- Python 3
- Cryptography Library (Fernet)
- JSON
- Base64

## Requirements

- Python 3.8+
- cryptography

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/kerberos-kdc-authentication-demo.git
cd kerberos-kdc-authentication-demo
```

Install the dependency:

```bash
pip install cryptography
```

## Usage

Run the demonstration:

```bash
python3 main.py
```

The program simulates the authentication of a user named `joana` and the authorization of access to a service named `impressora`.

## Security Concepts

- Authentication
- Ticket-based authentication
- Key Distribution Center (KDC)
- Ticket-Granting Ticket (TGT)
- Session keys
- Symmetric encryption
- Authentication protocols

## Academic Context

Developed as a practical exercise for the **Information Security** course to explore the basic principles of centralized authentication and ticket-based access control.

---

**Note:** This implementation is an educational simulation inspired by Kerberos. It is not a production-ready authentication system.
