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
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (1,'2024-01-10',1,2,2,3,1,3,'Cerulean Gym');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (2,'2024-02-12',1,4,2,10,4,4,'Pallet Town');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (3,'2024-03-05',2,3,3,4,3,2,'Pewter Gym');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (4,'2024-03-12',5,6,6,7,6,3,'Vermilion City');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (5,'2024-04-01',7,8,8,9,7,4,'Saffron Gym');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (6,'2024-04-15',9,10,17,20,10,5,'Viridian Gym');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (7,'2024-05-10',1,9,18,17,9,3,'Indigo Plateau');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (8,'2024-06-01',3,1,13,2,1,4,'Mt. Moon');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (9,'2024-07-14',10,4,11,10,10,6,'Nimbasa City');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (10,'2024-08-01',1,5,1,6,1,2,'Celadon Gym');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (11,'2024-09-10',11,12,23,26,11,4,'Unova League');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (12,'2024-09-14',13,14,29,31,13,3,'Striaton City');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (13,'2024-09-18',15,16,37,38,15,5,'Driftveil Gym');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (14,'2024-09-20',17,18,39,34,18,6,'Mistralton City');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (15,'2024-09-25',19,20,40,42,19,5,'Opelucid Gym');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (16,'2024-10-02',11,19,23,40,19,7,'Pokémon League Finals');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (17,'2024-10-05',12,15,26,37,15,4,'Nimbasa Gym');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (18,'2024-10-10',13,18,29,34,18,5,'Icirrus City');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (19,'2024-10-14',10,20,11,42,10,6,'Plasma Frigate');
INSERT INTO "Battles" ("battle_id","date","trainer1_id","trainer2_id","trainer1_pokemon_id","trainer2_pokemon_id","winner_trainer_id","rounds","location") VALUES (20,'2024-10-20',1,11,2,23,11,6,'World Championship');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (1,'Thunderbolt',90,100,'Electric');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (2,'Flamethrower',90,100,'Fire');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (3,'Surf',90,100,'Water');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (4,'Psychic',90,100,'Psychic');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (5,'Earthquake',100,100,'Ground');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (6,'Stone Edge',100,80,'Rock');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (7,'Ice Beam',90,100,'Ice');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (8,'Iron Tail',100,75,'Steel');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (9,'Aura Sphere',80,100,'Fighting');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (10,'Shadow Ball',80,100,'Ghost');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (11,'Dragon Claw',80,100,'Dragon');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (12,'Sludge Bomb',90,100,'Poison');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (13,'Body Slam',85,100,'Normal');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (14,'Hyper Beam',150,90,'Normal');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (15,'Fire Blast',110,85,'Fire');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (16,'Scald',80,100,'Water');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (17,'Dragon Dance',NULL,100,'Dragon');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (18,'Night Daze',85,95,'Dark');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (19,'Flame Charge',50,100,'Fire');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (20,'Flash Cannon',80,100,'Steel');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (21,'Air Slash',75,95,'Flying');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (22,'Dragon Pulse',85,100,'Dragon');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (23,'Shadow Sneak',40,100,'Ghost');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (24,'Giga Drain',75,100,'Grass');
INSERT INTO "Moves" ("move_id","name","power","accuracy","type") VALUES (25,'Bulldoze',60,100,'Ground');
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (1,'Pikachu','Mouse','Electric',NULL,35,55,40,1);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (2,'Charizard','Flame','Fire','Flying',78,84,78,1);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (3,'Starmie','Starshape','Water','Psychic',60,75,85,2);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (4,'Onix','Rock Snake','Rock','Ground',35,45,160,3);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (5,'Golem','Megaton','Rock','Ground',80,120,130,3);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (6,'Vileplume','Flower','Grass','Poison',75,80,85,5);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (7,'Raichu','Mouse','Electric',NULL,60,90,55,6);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (8,'Alakazam','Psi','Psychic',NULL,55,50,45,7);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (9,'Magmar','Spitfire','Fire',NULL,65,95,57,8);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (10,'Rhydon','Drill','Ground','Rock',105,130,120,9);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (11,'Zekrom','Deep Black','Dragon','Electric',100,150,120,10);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (12,'Lapras','Transport','Water','Ice',130,85,80,2);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (13,'Steelix','Iron Snake','Steel','Ground',75,85,200,3);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (14,'Growlithe','Puppy','Fire',NULL,55,70,45,6);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (15,'Kadabra','Psi','Psychic',NULL,40,35,30,7);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (16,'Arcanine','Legendary','Fire',NULL,90,110,80,6);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (17,'Weezing','Poison Gas','Poison',NULL,65,90,120,9);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (18,'Snorlax','Sleeping','Normal',NULL,160,110,65,1);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (19,'Gengar','Shadow','Ghost','Poison',60,65,60,9);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (20,'Lucario','Aura','Fighting','Steel',70,110,70,10);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (21,'Snivy','Grass Snake','Grass',NULL,45,45,55,11);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (22,'Servine','Grass Snake','Grass',NULL,60,60,75,11);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (23,'Serperior','Regal','Grass',NULL,75,75,95,11);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (24,'Tepig','Fire Pig','Fire',NULL,65,63,45,12);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (25,'Pignite','Fire Pig','Fire','Fighting',90,93,55,12);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (26,'Emboar','Mega Fire Pig','Fire','Fighting',110,123,65,12);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (27,'Oshawott','Sea Otter','Water',NULL,55,55,45,13);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (28,'Dewott','Discipline','Water',NULL,75,75,60,13);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (29,'Samurott','Formidable','Water',NULL,95,100,85,13);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (30,'Zorua','Tricky Fox','Dark',NULL,40,65,40,14);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (31,'Zoroark','Illusion Fox','Dark',NULL,60,105,60,14);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (32,'Axew','Tusk','Dragon',NULL,46,87,60,18);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (33,'Fraxure','Axe Jaw','Dragon',NULL,66,117,70,18);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (34,'Haxorus','Axe Jaw','Dragon',NULL,76,147,90,18);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (35,'Litwick','Candle','Ghost','Fire',50,30,55,15);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (36,'Lampent','Lamp','Ghost','Fire',60,40,60,15);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (37,'Chandelure','Luring','Ghost','Fire',60,145,90,15);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (38,'Excadrill','Subterrene','Ground','Steel',110,135,60,16);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (39,'Swanna','White Bird','Water','Flying',75,87,63,17);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (40,'Hydreigon','Brutal','Dark','Dragon',92,125,90,19);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (41,'Reuniclus','Multiplying','Psychic',NULL,110,65,75,20);
INSERT INTO "Pokemon" ("pokemon_id","name","species","type1","type2","base_hp","base_attack","base_defense","trainer_id") VALUES (42,'Klinklang','Gear','Steel',NULL,60,100,115,20);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (1,1,20);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (1,8,35);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (2,2,40);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (2,11,45);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (3,3,30);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (3,4,40);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (4,5,25);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (4,6,38);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (5,5,40);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (6,12,30);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (7,1,25);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (7,8,35);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (8,4,25);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (9,2,35);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (10,5,30);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (11,1,50);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (11,11,55);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (12,3,35);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (13,8,30);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (20,9,40);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (23,24,40);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (23,5,45);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (26,2,50);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (26,9,45);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (29,16,42);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (31,18,38);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (34,17,45);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (34,22,50);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (37,2,55);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (37,23,45);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (38,25,40);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (38,20,50);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (39,21,40);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (39,3,42);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (40,22,52);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (40,18,55);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (41,4,48);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (41,20,50);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (42,20,48);
INSERT INTO "Pokemon_Moves" ("pokemon_id","move_id","learned_level") VALUES (42,25,42);
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (1,'Ash Ketchum','Kanto',15,'Champion');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (2,'Misty','Kanto',17,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (3,'Brock','Kanto',18,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (4,'Gary Oak','Kanto',16,'Rival');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (5,'Erika','Kanto',20,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (6,'Lt. Surge','Kanto',25,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (7,'Sabrina','Kanto',23,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (8,'Blaine','Kanto',40,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (9,'Giovanni','Kanto',45,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (10,'N','Unova',19,'King of Plasma');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (11,'Hilbert','Unova',16,'Champion');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (12,'Hilda','Unova',16,'Trainer');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (13,'Cheren','Unova',17,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (14,'Bianca','Unova',17,'Assistant');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (15,'Elesa','Unova',21,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (16,'Clay','Unova',40,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (17,'Skyla','Unova',20,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (18,'Drayden','Unova',50,'Gym Leader');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (19,'Iris','Unova',15,'Champion');
INSERT INTO "Trainers" ("trainer_id","name","region","age","title") VALUES (20,'Colress','Unova',29,'Scientist');
COMMIT;
