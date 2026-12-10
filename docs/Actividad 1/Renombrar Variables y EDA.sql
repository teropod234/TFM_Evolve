SELECT * FROM fondos

ALTER TABLE fondos RENAME COLUMN "Ranking" TO ranking;
ALTER TABLE fondos RENAME COLUMN "ISIN" TO isin;
ALTER TABLE fondos RENAME COLUMN "Número CNMV" TO numero_cnmv;
ALTER TABLE fondos RENAME COLUMN "Nombre del Fondo" TO nombre_fondo;
ALTER TABLE fondos RENAME COLUMN "V. Liquidat" TO valor_liquidativo;

ALTER TABLE fondos RENAME COLUMN "Rentabilidad mes" TO rentabilidad_mes;
ALTER TABLE fondos RENAME COLUMN "Rentabilidad año" TO rentabilidad_anio;
ALTER TABLE fondos RENAME COLUMN "Rent. 1 año" TO rentabilidad_1_anio;
ALTER TABLE fondos RENAME COLUMN "Rent. 3 años" TO rentabilidad_3_anios;
ALTER TABLE fondos RENAME COLUMN "Rent. 5 años" TO rentabilidad_5_anios;
ALTER TABLE fondos RENAME COLUMN "Rent. 10 años" TO rentabilidad_10_anios;
ALTER TABLE fondos RENAME COLUMN "Rent. 15 años" TO rentabilidad_15_anios;
ALTER TABLE fondos RENAME COLUMN "Rent. 20 años" TO rentabilidad_20_anios;
ALTER TABLE fondos RENAME COLUMN "Rent. 25 años" TO rentabilidad_25_anios;

ALTER TABLE fondos RENAME COLUMN "Partícipes" TO participes;
ALTER TABLE fondos RENAME COLUMN "Suscripciones" TO suscripciones;
ALTER TABLE fondos RENAME COLUMN "Suscripciones año" TO suscripciones_anio;
ALTER TABLE fondos RENAME COLUMN "Reembolsos" TO reembolsos;
ALTER TABLE fondos RENAME COLUMN "Reembolsos año" TO reembolsos_anio;
ALTER TABLE fondos RENAME COLUMN "Suscripciones netas" TO suscripciones_netas;
ALTER TABLE fondos RENAME COLUMN "Suscripciones netas año" TO suscripciones_netas_anio;

ALTER TABLE fondos RENAME COLUMN "Patrimonio" TO patrimonio;
ALTER TABLE fondos RENAME COLUMN "Var. patrimonio mes" TO variacion_patrimonio_mes;
ALTER TABLE fondos RENAME COLUMN "Var. patrimonio año" TO variacion_patrimonio_anio;
ALTER TABLE fondos RENAME COLUMN "Grupo Financiero" TO grupo_financiero;
ALTER TABLE fondos RENAME COLUMN "Código gestora" TO codigo_gestora;
ALTER TABLE fondos RENAME COLUMN "Nombre gestora" TO nombre_gestora;
ALTER TABLE fondos RENAME COLUMN "tipo" TO tipo_fondo;


PRAGMA table_info(fondos);


