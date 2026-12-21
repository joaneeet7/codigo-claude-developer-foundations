-- 0002: tabla de pedidos. Aplicada el 17 de marzo de 2026.
CREATE TABLE pedidos (
    id          TEXT PRIMARY KEY,
    cliente_id  INTEGER NOT NULL REFERENCES clientes (id),
    importe     NUMERIC NOT NULL,
    estado      TEXT NOT NULL DEFAULT 'preparando'
);
