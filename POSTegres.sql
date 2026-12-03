CREATE TABLE IF NOT EXISTS staging_materials (
    material_id VARCHAR(20),
    material_name VARCHAR(100),
    quantity INTEGER,
    price NUMERIC(10, 2),
    supplier VARCHAR(100)
);


SELECT *
FROM staging_materials;


SELECT *
FROM staging_materials
ORDER BY material_id;


SELECT COUNT(*) AS total_records
FROM staging_materials;



CREATE TABLE IF NOT EXISTS materials_clean (
    material_id VARCHAR(20) PRIMARY KEY,
    material_name VARCHAR(100) NOT NULL,
    quantity INTEGER NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    supplier VARCHAR(100)
);

SELECT *
FROM materials_clean;


SELECT
    column_name,
    data_type
FROM information_schema.columns
WHERE table_name = 'materials_clean'
ORDER BY ordinal_position;

INSERT INTO materials_clean (
    material_id,
    material_name,
    quantity,
    price,
    supplier
)
SELECT
    TRIM(material_id),
    TRIM(material_name),
    quantity,
    price,
    TRIM(supplier)
FROM staging_materials
WHERE
    material_id IS NOT NULL
    AND TRIM(material_id) <> ''
    AND material_name IS NOT NULL
    AND TRIM(material_name) <> ''
    AND quantity >= 0
    AND price >= 0
ON CONFLICT (material_id) DO NOTHING;

SELECT *
FROM materials_clean
ORDER BY material_id;

SELECT COUNT(*) AS total_records
FROM materials_clean;


SELECT *
FROM materials_clean
WHERE material_id IS NULL
   OR material_name IS NULL
   OR supplier IS NULL;


SELECT *
FROM materials_clean
WHERE quantity < 0
   OR price < 0;


SELECT *
FROM materials_clean
ORDER BY material_id;



CREATE TABLE IF NOT EXISTS rejected_materials (
    rejection_id SERIAL PRIMARY KEY,
    material_id VARCHAR(20),
    material_name VARCHAR(100),
    quantity INTEGER,
    price NUMERIC(10, 2),
    supplier VARCHAR(100),
    rejection_reason TEXT,
    rejected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

SELECT *
FROM rejected_materials;

SELECT COUNT(*) FROM staging_materials;

SELECT COUNT(*) FROM materials_clean;


SELECT
    material_id,
    material_name,
    quantity,
    rejection_reason
FROM rejected_materials;


SELECT COUNT(*) FROM staging_materials;

SELECT COUNT(*) FROM materials_clean;

SELECT material_id, COUNT(*)
FROM rejected_materials
GROUP BY material_id;