CREATE TABLE IF NOT EXISTS core.data_sources (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    code text UNIQUE NOT NULL,
    name text NOT NULL,
    source_type text NOT NULL,
    enabled boolean NOT NULL DEFAULT true,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now()
);

INSERT INTO core.data_sources(code, name, source_type) VALUES
('wialon', 'Wialon', 'fleet'),
('arvento', 'Arvento', 'fleet'),
('traccar', 'Traccar', 'fleet'),
('petrol', 'Petrol', 'fuel'),
('shell', 'Shell', 'fuel'),
('turpak', 'Turpak', 'fuel'),
('google_maps', 'Google Maps Platform', 'geo'),
('onec', '1C', 'enterprise')
ON CONFLICT (code) DO NOTHING;

CREATE TABLE IF NOT EXISTS core.vehicles (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    canonical_plate text,
    normalized_plate text,
    vin text,
    make text,
    model text,
    company_id uuid,
    active boolean NOT NULL DEFAULT true,
    valid_from timestamptz NOT NULL DEFAULT now(),
    valid_to timestamptz,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_vehicles_normalized_plate ON core.vehicles(normalized_plate);
CREATE INDEX IF NOT EXISTS ix_vehicles_vin ON core.vehicles(vin);

CREATE TABLE IF NOT EXISTS core.vehicle_external_ids (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    vehicle_id uuid NOT NULL REFERENCES core.vehicles(id) ON DELETE CASCADE,
    source_code text NOT NULL REFERENCES core.data_sources(code),
    external_id text NOT NULL,
    external_name text,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    valid_from timestamptz NOT NULL DEFAULT now(),
    valid_to timestamptz,
    UNIQUE(source_code, external_id)
);

CREATE TABLE IF NOT EXISTS core.drivers (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    full_name text NOT NULL,
    personnel_no text,
    active boolean NOT NULL DEFAULT true,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS core.driver_external_ids (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    driver_id uuid NOT NULL REFERENCES core.drivers(id) ON DELETE CASCADE,
    source_code text NOT NULL REFERENCES core.data_sources(code),
    external_id text NOT NULL,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    UNIQUE(source_code, external_id)
);

CREATE TABLE IF NOT EXISTS core.geozones (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    name text NOT NULL,
    geometry geometry(Geometry, 4326),
    source_code text REFERENCES core.data_sources(code),
    external_id text,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_geozones_geometry ON core.geozones USING gist(geometry);
