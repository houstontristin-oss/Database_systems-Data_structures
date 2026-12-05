BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "Battles" (
	"battle_id"	INTEGER,
	"date"	TEXT NOT NULL,
	"trainer1_id"	INTEGER NOT NULL,
	"trainer2_id"	INTEGER NOT NULL,
	"trainer1_pokemon_id"	INTEGER NOT NULL,
	"trainer2_pokemon_id"	INTEGER NOT NULL,
	"winner_trainer_id"	INTEGER,
	"rounds"	INTEGER,
	"location"	TEXT,
	PRIMARY KEY("battle_id"),
	FOREIGN KEY("trainer1_id") REFERENCES "Trainers"("trainer_id"),
	FOREIGN KEY("trainer1_pokemon_id") REFERENCES "Pokemon"("pokemon_id"),
	FOREIGN KEY("trainer2_id") REFERENCES "Trainers"("trainer_id"),
	FOREIGN KEY("trainer2_pokemon_id") REFERENCES "Pokemon"("pokemon_id"),
	FOREIGN KEY("winner_trainer_id") REFERENCES "Trainers"("trainer_id")
);
CREATE TABLE IF NOT EXISTS "Moves" (
	"move_id"	INTEGER,
	"name"	TEXT NOT NULL,
	"power"	INTEGER,
	"accuracy"	INTEGER,
	"type"	TEXT,
	PRIMARY KEY("move_id")
);
CREATE TABLE IF NOT EXISTS "Pokemon" (
	"pokemon_id"	INTEGER,
	"name"	TEXT NOT NULL,
	"species"	TEXT NOT NULL,
	"type1"	TEXT NOT NULL,
	"type2"	TEXT,
	"base_hp"	INTEGER,
	"base_attack"	INTEGER,
	"base_defense"	INTEGER,
	"trainer_id"	INTEGER,
	PRIMARY KEY("pokemon_id"),
	FOREIGN KEY("trainer_id") REFERENCES "Trainers"("trainer_id")
);
CREATE TABLE IF NOT EXISTS "Pokemon_Moves" (
	"pokemon_id"	INTEGER,
	"move_id"	INTEGER,
	"learned_level"	INTEGER,
	PRIMARY KEY("pokemon_id","move_id"),
	FOREIGN KEY("move_id") REFERENCES "Moves"("move_id"),
	FOREIGN KEY("pokemon_id") REFERENCES "Pokemon"("pokemon_id")
);
CREATE TABLE IF NOT EXISTS "Trainers" (
	"trainer_id"	INTEGER,
	"name"	TEXT NOT NULL,
	"region"	TEXT,
	"age"	INTEGER,
	"title"	TEXT,
	PRIMARY KEY("trainer_id")
);
COMMIT;
