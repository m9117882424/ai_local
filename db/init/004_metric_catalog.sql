CREATE TABLE IF NOT EXISTS core.metric_definitions (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    code text NOT NULL,
    version integer NOT NULL DEFAULT 1,
    name text NOT NULL,
    unit text,
    description text NOT NULL,
    formula text,
    source_priority jsonb NOT NULL DEFAULT '[]'::jsonb,
    active boolean NOT NULL DEFAULT true,
    approved_by text,
    approved_at timestamptz,
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE(code, version)
);

INSERT INTO core.metric_definitions(code, version, name, unit, description) VALUES
('mileage_km', 1, 'Пробег', 'km', 'Канонический пробег. Формула и приоритет источников утверждаются отдельно.'),
('fuel_liters', 1, 'Выданное топливо', 'L', 'Топливо из Petrol/Shell/Turpak и внутренних источников с provenance.'),
('fuel_l_per_100km', 1, 'Расход топлива на 100 км', 'L/100km', 'Расчётный показатель на основе утверждённых fuel_liters и mileage_km.'),
('idle_duration', 1, 'Простой/холостой ход', 'seconds', 'Определение зависит от источника и утверждённой бизнес-логики.'),
('efficiency_pct', 1, 'Эффективность', '%', 'Корпоративный показатель; формула должна быть версионирована.')
ON CONFLICT (code, version) DO NOTHING;
