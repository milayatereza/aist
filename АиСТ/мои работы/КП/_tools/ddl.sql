-- Платформа телемедицинских консультаций. Даталогическая модель (PostgreSQL)
CREATE TABLE organization (
    id           BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name         VARCHAR(300) NOT NULL,
    ogrn         VARCHAR(15)  NOT NULL UNIQUE,
    in_registry  BOOLEAN      NOT NULL DEFAULT FALSE
);

CREATE TABLE user_account (
    id          BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    esia_oid    VARCHAR(64) NOT NULL UNIQUE,
    role        VARCHAR(20) NOT NULL
                CHECK (role IN ('PATIENT','REPRESENTATIVE','DOCTOR','ADMIN','SECURITY')),
    status      VARCHAR(10) NOT NULL DEFAULT 'ACTIVE'
                CHECK (status IN ('ACTIVE','BLOCKED')),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE patient (
    id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_account_id  BIGINT NOT NULL UNIQUE REFERENCES user_account(id),
    birth_date       DATE   NOT NULL
);

CREATE TABLE doctor (
    id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_account_id  BIGINT NOT NULL UNIQUE REFERENCES user_account(id),
    organization_id  BIGINT NOT NULL REFERENCES organization(id),
    registry_number  VARCHAR(30) NOT NULL,
    in_registry      BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE guardianship (
    id                      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id              BIGINT NOT NULL REFERENCES patient(id),
    representative_acc_id   BIGINT NOT NULL REFERENCES user_account(id),
    basis                   VARCHAR(200) NOT NULL,
    valid_to                DATE,
    UNIQUE (patient_id, representative_acc_id)
);

CREATE TABLE appointment (
    id             BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id     BIGINT NOT NULL REFERENCES patient(id),
    doctor_id      BIGINT NOT NULL REFERENCES doctor(id),
    form           VARCHAR(10) NOT NULL CHECK (form IN ('EMERGENCY','URGENT','PLANNED')),
    starts_at      TIMESTAMPTZ NOT NULL,
    answer_due_at  TIMESTAMPTZ,
    status         VARCHAR(12) NOT NULL DEFAULT 'BOOKED'
                   CHECK (status IN ('BOOKED','DONE','CANCELLED'))
);
CREATE UNIQUE INDEX uq_appointment_slot
    ON appointment (doctor_id, starts_at) WHERE status <> 'CANCELLED';

CREATE TABLE consultation (
    id              BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    appointment_id  BIGINT NOT NULL UNIQUE REFERENCES appointment(id),
    mode            VARCHAR(10) NOT NULL CHECK (mode IN ('REALTIME','DEFERRED')),
    started_at      TIMESTAMPTZ,
    finished_at     TIMESTAMPTZ,
    CHECK (finished_at IS NULL OR started_at IS NULL OR finished_at >= started_at)
);

CREATE TABLE identification_event (
    id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    consultation_id  BIGINT NOT NULL REFERENCES consultation(id),
    account_id       BIGINT NOT NULL REFERENCES user_account(id),
    method           VARCHAR(12) NOT NULL CHECK (method IN ('ESIA','EBS','DOCTOR_CHECK')),
    result           VARCHAR(10) NOT NULL
                     CHECK (result IN ('CONFIRMED','REJECTED','MATCH','NO_MATCH','ERROR')),
    ebs_request_id   VARCHAR(64),
    created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
    CHECK ((method = 'EBS' AND result IN ('MATCH','NO_MATCH','ERROR') AND ebs_request_id IS NOT NULL)
        OR (method <> 'EBS' AND result IN ('CONFIRMED','REJECTED') AND ebs_request_id IS NULL))
);
CREATE INDEX ix_ident_consultation ON identification_event (consultation_id, created_at);

CREATE TABLE biometric_consent (
    id          BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id  BIGINT NOT NULL REFERENCES patient(id),
    signer_id   BIGINT NOT NULL REFERENCES user_account(id),
    signed_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
    signature   BYTEA NOT NULL,
    revoked_at  TIMESTAMPTZ,
    CHECK (revoked_at IS NULL OR revoked_at > signed_at)
);
CREATE UNIQUE INDEX uq_active_consent ON biometric_consent (patient_id) WHERE revoked_at IS NULL;

CREATE TABLE conclusion (
    id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    consultation_id  BIGINT NOT NULL REFERENCES consultation(id),
    body             TEXT NOT NULL,
    emr_ref          VARCHAR(64),
    signature        BYTEA,
    signed_at        TIMESTAMPTZ,
    CHECK ((signature IS NULL) = (signed_at IS NULL))
);

CREATE TABLE media_record (
    id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    consultation_id  BIGINT NOT NULL REFERENCES consultation(id),
    kind             VARCHAR(10) NOT NULL CHECK (kind IN ('VIDEO','AUDIO','CHAT','IMAGE','DOCUMENT')),
    storage_key      VARCHAR(200) NOT NULL,
    created_on       DATE NOT NULL DEFAULT CURRENT_DATE,
    retain_until     DATE NOT NULL,
    CHECK (retain_until >= created_on + 365)
);
CREATE INDEX ix_media_retention ON media_record (retain_until);

CREATE TABLE audit_log (
    id           BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    account_id   BIGINT NOT NULL REFERENCES user_account(id),
    action       VARCHAR(40) NOT NULL,
    object_type  VARCHAR(40),
    object_id    BIGINT,
    created_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX ix_audit_account_time ON audit_log (account_id, created_at);
