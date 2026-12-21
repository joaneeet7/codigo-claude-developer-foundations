-- 0001: tabla de clientes. Aplicada el 3 de marzo de 2026.
CREATE TABLE clientes (
    id      INTEGER PRIMARY KEY,
    nombre  TEXT NOT NULL,
    correo  TEXT NOT NULL UNIQUE
);
