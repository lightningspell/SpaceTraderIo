"""
This Programm is used to test the api_interaction programm
"""
from unittest.mock import MagicMock, patch
from api_client import ApiError
import api_interaction
import space_trader_classes 
import pytest

"""
- Zu testen ist:
- Agenten erstellen und bekommen
- Waypoint bekommen -> inkl. orbitale und traits
- Systeme bekommen 
- Kurfassugn von allen Systemen bekommen
- Resets

Herausforderungen:
- API nicht direkt aufrufen sondern die Antworten mocken
- Geschwindigkeit schnell halten und dennoch alle Teilbereiche erreichen
- Datenbasis nicht verändern

"""

# define sample responses of the API
API_AGENT = {
                "data": {
                    "agent": {
                        "symbol": "test1",
                        "headquarters": "X1-FGC2",
                        "credits": 1,
                        "shipCount": 1 
                    },
                    "faction": {
                        "symbol":"COSMIC"
                    },
                    "accountId": "test1",
                    "token": "testtoken",
                }
            }
API_RESET = {'status': 'SpaceTraders is currently online and available to play', 'version': 'v2.3.0', 'resetDate': '2026-12-06', 'description': 'SpaceTraders is a headless API and fleet-management game where players can work together or against each other to trade, explore, expand, and conquer in a dynamic and growing universe. Build your own UI, write automated scripts, or just play the game from the comfort of your terminal. The game is currently in alpha and is under active development.', 'stats': {'agents': 241, 'ships': 28621, 'systems': 7020, 'waypoints': 202020, 'accounts': 11364}, 'health': {'lastMarketUpdate': '2026-12-09T20:06:11.125Z'}, 'leaderboards': {'mostCredits': [{'agentSymbol': 'UWOT', 'credits': 2115743864}, {'agentSymbol': 'GOBBLICIDE', 'credits': 1428181318}, {'agentSymbol': 'BLOODWATTLE', 'credits': 1023090334}, {'agentSymbol': 'TIPTAP', 'credits': 965651719}, {'agentSymbol': 'WHATER', 'credits': 707512348}, {'agentSymbol': 'A73', 'credits': 647423614}, {'agentSymbol': 'TANDEM', 'credits': 528767151}, {'agentSymbol': 'VEPRINE-E', 'credits': 508420067}, {'agentSymbol': 'JEANLUC', 'credits': 487018111}, {'agentSymbol': 'FIRST-AGENT', 'credits': 454970662}, {'agentSymbol': 'HERMES-BRAVO', 'credits': 109408231}, {'agentSymbol': 'STEVE-4NQY', 'credits': 107109788}, {'agentSymbol': 'ODI', 'credits': 62322022}, {'agentSymbol': 'ALIEN-1', 'credits': 59556248}, {'agentSymbol': 'LITTLE_WEIRDO', 'credits': 59472364}], 'mostSubmittedCharts': [{'agentSymbol': 'FIRST-AGENT', 'chartCount': 27232}, {'agentSymbol': 'UWOT', 'chartCount': 15090}, {'agentSymbol': 'JEANLUC', 'chartCount': 14025}, {'agentSymbol': 'LITTLE_WEIRDO', 'chartCount': 11679}, {'agentSymbol': 'A73', 'chartCount': 11580}]}, 'serverResets': {'next': '2026-12-13T13:00:00.000Z', 'frequency': 'weekly'}, 'announcements': [{'title': 'Server Resets', 'body': 'We will be doing complete server resets frequently during the alpha to deploy fixes, add new features, and balance the game. Resets will typically be conducted on Saturday mornings. Previous access tokens will no longer be valid after the reset and you will need to re-register your agent. Take this as an opportunity to try and make it to the top of the leaderboards!'}, {'title': 'Support Us', 'body': 'Supporters of SpaceTraders can reserve their agent call sign between resets. Consider donating to support our development: https://https://my.spacetraders.io'}, {'title': 'Discord', 'body': "Our Discord community is very active and helpful. Share what you're working on, ask questions, and get help from other players and the developers: https://discord.com/invite/jh6zurdWk5"}], 'links': [{'name': 'Website', 'url': 'https://spacetraders.io'}, {'name': 'Documentation', 'url': 'https://spacetraders.io'}, {'name': 'Playground', 'url': 'https://spacetraders.io/playground'}, {'name': 'API Reference', 'url': 'https://spacetraders.io/openapi'}, {'name': 'OpenAPI Spec - Bundled', 'url': 'https://api.spacetraders.io/v2//documentation/json'}, {'name': 'Discord', 'url': 'https://discord.com/invite/jh6zurdWk5'}, {'name': 'Support Us', 'url': 'https://my.spacetraders.io'}, {'name': 'Report Issues', 'url': 'https://github.com/SpaceTradersAPI/api-docs/issues'}, {'name': 'Wiki', 'url': 'https://github.com/SpaceTradersAPI/api-docs/wiki'}, {'name': 'Account Portal', 'url': 'https://my.spacetraders.io'}, {'name': 'Twitter', 'url': 'https://twitter.com/SpaceTradersAPI'}]}
API_ALL_FACTIONS = {'data': [{'symbol': 'COSMIC', 'name': 'Cosmic Engineers', 'description': 'The Cosmic Engineers are a group of highly advanced scientists and engineers who seek to terraform and colonize new worlds, pushing the boundaries of technology and exploration.', 'traits': [{'symbol': 'INNOVATIVE', 'name': 'Innovative', 'description': 'Willing to try new and untested ideas. Sometimes able to come up with creative and original solutions to problems, and may be able to think outside the box. Sometimes at the forefront of technological or social change, and may be willing to take risks in order to advance the boundaries of human knowledge and understanding.'}, {'symbol': 'BOLD', 'name': 'Bold', 'description': 'Unafraid to take risks and challenge the status quo. Sometimes willing to do things that others would not dare, and may be able to overcome obstacles and challenges that would be insurmountable for others. Sometimes able to inspire and motivate others to take bold action as well.'}, {'symbol': 'VISIONARY', 'name': 'Visionary', 'description': 'Possessing a clear and compelling vision for the future. Sometimes able to see beyond the present and anticipate the needs and challenges of tomorrow. Sometimes able to inspire and guide others towards a better and brighter future, and may be willing to take bold and decisive action to make their vision a reality.'}, {'symbol': 'CURIOUS', 'name': 'Curious', 'description': 'Possessing a strong desire to learn and explore. Sometimes interested in a wide range of topics and may be willing to take risks in order to satisfy their curiosity. Sometimes able to think outside the box and come up with creative solutions to challenges.'}], 'isRecruiting': True, 'headquarters': 'X1-KH30'}, {'symbol': 'GALACTIC', 'name': 'Galactic Alliance', 'description': 'The Galactic Alliance is a coalition of planets and factions that have banded together for mutual protection and support, working together to defend against external threats and promote cooperation.', 'traits': [{'symbol': 'COOPERATIVE', 'name': 'Cooperative', 'description': 'Willing to work together with others in order to achieve common goals. Sometimes able to coordinate and cooperate effectively, using their collective strengths and resources to overcome challenges and achieve success. Often prioritize collaboration and teamwork over individual achievement.'}, {'symbol': 'UNITED', 'name': 'United', 'description': 'Strongly united and cohesive, often with a strong sense of shared identity and purpose. Sometimes able to work together effectively and efficiently, and may be difficult to divide or conquer. Sometimes able to overcome challenges that would be insurmountable for a less united group.'}, {'symbol': 'PEACEFUL', 'name': 'Peaceful', 'description': 'Dedicated to maintaining peace and harmony. Sometimes reluctant to engage in conflict, and may prefer to resolve disputes through negotiation and compromise. Sometimes able to provide sanctuary or aid to those in need, but may also be vulnerable to aggression from other factions.'}, {'symbol': 'STRATEGIC', 'name': 'Strategic', 'description': 'Skilled in the art of strategy and planning. Sometimes able to think ahead and anticipate the actions of others, and may be able to develop effective plans to achieve their goals. Sometimes able to make calculated risks and sacrifices in order to gain a strategic advantage.'}], 'isRecruiting': True, 'headquarters': 'X1-HC70'}, {'symbol': 'QUANTUM', 'name': 'Quantum Federation', 'description': 'The Quantum Federation is a group of planets and factions that have joined together to share knowledge and technology, using their collective expertise to advance the science and technology of the galaxy.', 'traits': [{'symbol': 'INTELLIGENT', 'name': 'Intelligent', 'description': 'Possessing a high level of intelligence and analytical ability. Sometimes skilled in a wide range of fields, including science, technology, and engineering. Often have a strong curiosity and a desire to understand the mysteries of the universe.'}, {'symbol': 'RESEARCH_FOCUSED', 'name': 'Research-Focused', 'description': 'Dedicated to advancing knowledge and understanding through research and experimentation. Often have a strong focus on scientific and technological development, and may be willing to take risks and explore new ideas in order to make progress.'}, {'symbol': 'COLLABORATIVE', 'name': 'Collaborative', 'description': 'Known for their ability to work well with others. Sometimes willing to share resources, knowledge, and expertise in order to achieve common goals. Often have a strong sense of community and cooperation, and may prioritize the needs of the group over those of the individual.'}, {'symbol': 'PROGRESSIVE', 'name': 'Progressive', 'description': 'Open to new ideas and change. Sometimes willing to embrace new technologies and ways of thinking, and may prioritize the advancement of knowledge and understanding over tradition and established ways of doing things.'}], 'isRecruiting': True, 'headquarters': 'X1-TB55'}, {'symbol': 'DOMINION', 'name': 'Stellar Dominion', 'description': 'The Stellar Dominion is a powerful, expansionist faction that seeks to conquer and control as many systems as possible, using their advanced technology and military might to dominate their rivals.', 'traits': [{'symbol': 'MILITARISTIC', 'name': 'Militaristic', 'description': 'Focused on building and maintaining a strong military force. Often prioritize military power and readiness over other concerns, and may be quick to engage in conflict or aggression in order to achieve their goals.'}, {'symbol': 'AGGRESSIVE', 'name': 'Aggressive', 'description': 'Quick to engage in conflict or aggression, often without provocation. Sometimes unpredictable and difficult to negotiate with, and may prioritize their own interests over the needs of others.'}, {'symbol': 'IMPERIALISTIC', 'name': 'Imperialistic', 'description': 'Dedicated to expanding their territory and influence. Often seek to conquer or subjugate other factions, and may have a hierarchical and authoritarian structure. Often prioritize the interests of their own faction over the needs of others.'}, {'symbol': 'INDUSTRIOUS', 'name': 'Industrious', 'description': 'Known for their hard work and dedication. Highly productive and efficient, with a focus on maximizing their output. Sometimes able to produce large quantities of goods or resources, but may also be vulnerable to exploitation or overwork.'}], 'isRecruiting': True, 'headquarters': 'X1-DN67'}, {'symbol': 'ASTRO', 'name': 'Astro-Salvage Alliance', 'description': 'The Astro-Salvage Alliance is a group of scavengers and salvagers who search the galaxy for ancient artifacts and valuable technology, often combing through old ship battlegrounds and derelict space stations.', 'traits': [{'symbol': 'SCAVENGERS', 'name': 'Scavengers', 'description': 'Skilled at finding and salvaging valuable resources and materials from abandoned or derelict ships, space stations, and other structures. Resourceful and able to make the most out of what others have left behind.'}, {'symbol': 'TREASURE_HUNTERS', 'name': 'Treasure Hunters', 'description': 'Always on the lookout for valuable artifacts, ancient relics, and other rare and valuable items. Curious and willing to take risks in order to uncover hidden treasures and secrets of the universe.'}, {'symbol': 'RESOURCEFUL', 'name': 'Resourceful', 'description': 'Known for their ingenuity and ability to make the most out of limited resources. Able to improvise and adapt to changing circumstances, using whatever is available to them in order to overcome challenges and achieve their goals.'}, {'symbol': 'DEXTEROUS', 'name': 'Dexterous', 'description': 'Skilled in the use of their hands and able to perform complex tasks with precision and accuracy. Known for their manual dexterity and ability to manipulate objects with ease, making them valuable in a wide range of tasks and activities.'}], 'isRecruiting': True, 'headquarters': 'X1-GS52'}, {'symbol': 'CORSAIRS', 'name': 'Seventh Space Corsairs', 'description': 'The Seventh Space Corsairs are a feared group of pirates and raiders who operate throughout the galaxy, preying on merchant ships and plundering valuable cargo.', 'traits': [{'symbol': 'UNPREDICTABLE', 'name': 'Unpredictable', 'description': 'Difficult to predict or anticipate, with a tendency to act in unexpected or chaotic ways.'}, {'symbol': 'BRUTAL', 'name': 'Brutal', 'description': 'Fierce and ruthless, with a willingness to use violence or intimidation to achieve their goals. Often feared or respected by others, but may also be viewed as a threat or enemy by those who oppose their methods.'}, {'symbol': 'FLEETING', 'name': 'Fleeting', 'description': 'Not permanently settled in one place, with a tendency to move frequently or unpredictably. Sometimes difficult to find or track, but may also be able to take advantage of opportunities or evade threats by moving quickly or unexpectedly.'}, {'symbol': 'ADAPTABLE', 'name': 'Adaptable', 'description': 'Quick to adapt to changing circumstances, with the ability to adjust their plans or strategies in response to new information or challenges. Sometimes able to thrive in a wide range of environments or situations, but may also be vulnerable to sudden or unexpected changes.'}], 'isRecruiting': True, 'headquarters': 'X1-GX34'}, {'symbol': 'VOID', 'name': 'Voidfarers', 'description': 'The Voidfarers are a group of nomadic traders and adventurers who travel the galaxy in search of riches and adventure, willing to take risks and explore the unknown.', 'traits': [{'symbol': 'DARING', 'name': 'Daring', 'description': 'Willing to take risks and challenges. Sometimes unafraid to explore new and unknown territories, and may be willing to take bold and decisive action in order to achieve their goals. Sometimes able to overcome challenges that would be insurmountable for others.'}, {'symbol': 'EXPLORATORY', 'name': 'Exploratory', 'description': 'Dedicated to exploration and discovery. Sometimes interested in mapping new territories and uncovering the secrets of the universe. Sometimes able to overcome obstacles and challenges in order to advance the boundaries of human knowledge and understanding.'}, {'symbol': 'RESOURCEFUL', 'name': 'Resourceful', 'description': 'Known for their ingenuity and ability to make the most out of limited resources. Able to improvise and adapt to changing circumstances, using whatever is available to them in order to overcome challenges and achieve their goals.'}, {'symbol': 'FLEXIBLE', 'name': 'Flexible', 'description': 'Able to adapt to changing circumstances and environments. Sometimes able to quickly switch between different strategies and tactics in order to respond to new challenges or opportunities. Sometimes able to improvise and think on their feet, making them difficult to predict or outmaneuver.'}], 'isRecruiting': True, 'headquarters': 'X1-CB49'}, {'symbol': 'OBSIDIAN', 'name': 'Obsidian Syndicate', 'description': 'The Obsidian Syndicate is a secretive and powerful organization, often involved in illicit activities. They have a vast network of informants and are known for their intelligence capabilities. Not much is known about their actual structure or aims, as they are a highly guarded faction.', 'traits': [{'symbol': 'SECRETIVE', 'name': 'Secretive', 'description': 'Guarded and secretive, with a tendency to keep their plans and activities hidden from others. Sometimes difficult to negotiate with or trust, but often have valuable information or resources that they are willing to share with the right partners.'}, {'symbol': 'INTELLIGENT', 'name': 'Intelligent', 'description': 'Possessing a high level of intelligence and analytical ability. Sometimes skilled in a wide range of fields, including science, technology, and engineering. Often have a strong curiosity and a desire to understand the mysteries of the universe.'}, {'symbol': 'SMUGGLERS', 'name': 'Smugglers', 'description': 'Skilled at moving goods or people across borders or through restricted areas. Sometimes able to avoid detection or interception, and may be able to find hidden or secret routes. Sometimes able to evade or bypass regulations or controls, and may be willing to engage in illegal or risky activities in order to achieve their goals.'}, {'symbol': 'UNPREDICTABLE', 'name': 'Unpredictable', 'description': 'Difficult to predict or anticipate, with a tendency to act in unexpected or chaotic ways.'}], 'isRecruiting': True, 'headquarters': 'X1-XP31'}, {'symbol': 'AEGIS', 'name': 'Aegis Collective', 'description': 'The Aegis Collective is a group of fortified settlements united under a common goal: survival. They focus on defensive strategies and are known to be exceptionally self-sufficient. Despite their somewhat closed-off nature, they are always willing to take in those who need protection.', 'traits': [{'symbol': 'DEFENSIVE', 'name': 'Defensive', 'description': 'Prepared and able to defend themselves against potential threats. Often have strong military forces or defensive capabilities, but may also be vulnerable to surprise attacks or other forms of aggression.'}, {'symbol': 'SELF_SUFFICIENT', 'name': 'Self-Sufficient', 'description': 'Able to sustain themselves without relying on others for support or resources. Sometimes independent and self-reliant, but may also be isolated or vulnerable to external threats.'}, {'symbol': 'PROUD', 'name': 'Proud', 'description': 'Proud of their heritage, culture, or achievements, with a strong sense of identity and self-respect. Sometimes resistant to change or outside influence, and may be willing to defend their beliefs or values against challenges or threats.'}, {'symbol': 'WELCOMING', 'name': 'Welcoming', 'description': 'Friendly and hospitable, with a tendency to be open and welcoming to outsiders. Sometimes a valuable source of information and resources for travelers and traders, but may also be vulnerable to exploitation or manipulation by more powerful factions.'}], 'isRecruiting': True, 'headquarters': 'X1-UG23'}, {'symbol': 'UNITED', 'name': 'United Independent Settlements', 'description': 'The United Independent Settlements is a loose coalition of small settlements and outposts that have joined together for mutual support and protection, working to defend their independence against larger factions and protect their way of life.', 'traits': [{'symbol': 'SELF_SUFFICIENT', 'name': 'Self-Sufficient', 'description': 'Able to sustain themselves without relying on others for support or resources. Sometimes independent and self-reliant, but may also be isolated or vulnerable to external threats.'}, {'symbol': 'DEFENSIVE', 'name': 'Defensive', 'description': 'Prepared and able to defend themselves against potential threats. Often have strong military forces or defensive capabilities, but may also be vulnerable to surprise attacks or other forms of aggression.'}, {'symbol': 'PROUD', 'name': 'Proud', 'description': 'Proud of their heritage, culture, or achievements, with a strong sense of identity and self-respect. Sometimes resistant to change or outside influence, and may be willing to defend their beliefs or values against challenges or threats.'}, {'symbol': 'DIVERSE', 'name': 'Diverse', 'description': 'Comprised of a diverse range of individuals, cultures, or beliefs. Sometimes able to offer a wide range of perspectives and expertise, but may also face challenges in achieving unity or consensus.'}], 'isRecruiting': True, 'headquarters': 'X1-PN28'}], 'meta': {'total': 19, 'page': 1, 'limit': 10}}
EXPECTED_FACTIONS = [
    space_trader_classes.Faction(reset_id=1, symbol='COSMIC', name='Cosmic Engineers', description='The Cosmic Engineers are a group of highly advanced scientists and engineers who seek to terraform and colonize new worlds, pushing the boundaries of technology and exploration.', hq_waypoint='X1-KH30', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='GALACTIC', name='Galactic Alliance', description='The Galactic Alliance is a coalition of planets and factions that have banded together for mutual protection and support, working together to defend against external threats and promote cooperation.', hq_waypoint='X1-HC70', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='QUANTUM', name='Quantum Federation', description='The Quantum Federation is a group of planets and factions that have joined together to share knowledge and technology, using their collective expertise to advance the science and technology of the galaxy.', hq_waypoint='X1-TB55', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='DOMINION', name='Stellar Dominion', description='The Stellar Dominion is a powerful, expansionist faction that seeks to conquer and control as many systems as possible, using their advanced technology and military might to dominate their rivals.', hq_waypoint='X1-DN67', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='ASTRO', name='Astro-Salvage Alliance', description='The Astro-Salvage Alliance is a group of scavengers and salvagers who search the galaxy for ancient artifacts and valuable technology, often combing through old ship battlegrounds and derelict space stations.', hq_waypoint='X1-GS52', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='CORSAIRS', name='Seventh Space Corsairs', description='The Seventh Space Corsairs are a feared group of pirates and raiders who operate throughout the galaxy, preying on merchant ships and plundering valuable cargo.', hq_waypoint='X1-GX34', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='VOID', name='Voidfarers', description='The Voidfarers are a group of nomadic traders and adventurers who travel the galaxy in search of riches and adventure, willing to take risks and explore the unknown.', hq_waypoint='X1-CB49', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='OBSIDIAN', name='Obsidian Syndicate', description='The Obsidian Syndicate is a secretive and powerful organization, often involved in illicit activities. They have a vast network of informants and are known for their intelligence capabilities. Not much is known about their actual structure or aims, as they are a highly guarded faction.', hq_waypoint='X1-XP31', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='AEGIS', name='Aegis Collective', description='The Aegis Collective is a group of fortified settlements united under a common goal: survival. They focus on defensive strategies and are known to be exceptionally self-sufficient. Despite their somewhat closed-off nature, they are always willing to take in those who need protection.', hq_waypoint='X1-UG23', is_recruiting=True),
    space_trader_classes.Faction(reset_id=1, symbol='UNITED', name='United Independent Settlements', description='The United Independent Settlements is a loose coalition of small settlements and outposts that have joined together for mutual support and protection, working to defend their independence against larger factions and protect their way of life.', hq_waypoint='X1-PN28', is_recruiting=True),
]
API_Waypoint = {'data': {'symbol': 'X1-DU81-BX1X', 'type': 'GAS_GIANT', 'systemSymbol': 'X1-DU81', 'x': 3, 'y': -17, 'orbitals': [{'symbol': 'X1-DU81-XC2X'}, {'symbol': 'X1-DU81-BX3F'}, {'symbol': 'X1-DU81-CB4E'}, {'symbol': 'X1-DU81-ZE5Z'}], 'traits': [{'symbol': 'UNCHARTED', 'name': 'Uncharted', 'description': 'An unexplored region of space, full of potential discoveries and hidden dangers.'}], 'isUnderConstruction': False, 'modifiers': []}}
API_Sytem = {'data': {'symbol': 'X1-DU81', 'sectorSymbol': 'X1', 'type': 'BLUE_STAR', 'x': 2509, 'y': -1272, 'waypoints': [{'symbol': 'X1-DU81-BX1X', 'type': 'GAS_GIANT', 'x': 3, 'y': -17, 'orbitals': [{'symbol': 'X1-DU81-XC2X'}, {'symbol': 'X1-DU81-BX3F'}, {'symbol': 'X1-DU81-CB4E'}, {'symbol': 'X1-DU81-ZE5Z'}]}, {'symbol': 'X1-DU81-AE6C', 'type': 'GAS_GIANT', 'x': 8, 'y': -40, 'orbitals': [{'symbol': 'X1-DU81-DZ7C'}, {'symbol': 'X1-DU81-XD8A'}]}, {'symbol': 'X1-DU81-XX9Z', 'type': 'GAS_GIANT', 'x': -124, 'y': 392, 'orbitals': [{'symbol': 'X1-DU81-X10X'}, {'symbol': 'X1-DU81-A11D'}, {'symbol': 'X1-DU81-A12F'}]}, {'symbol': 'X1-DU81-D13B', 'type': 'JUMP_GATE', 'x': 406, 'y': 197, 'orbitals': []}, {'symbol': 'X1-DU81-D14A', 'type': 'FUEL_STATION', 'x': 209, 'y': 101, 'orbitals': []}, {'symbol': 'X1-DU81-B15A', 'type': 'ASTEROID', 'x': -122, 'y': 361, 'orbitals': []}, {'symbol': 'X1-DU81-X16X', 'type': 'ASTEROID', 'x': -140, 'y': 295, 'orbitals': []}, {'symbol': 'X1-DU81-E17X', 'type': 'ASTEROID', 'x': -179, 'y': 297, 'orbitals': []}, {'symbol': 'X1-DU81-E18B', 'type': 'ASTEROID', 'x': -311, 'y': 173, 'orbitals': []}, {'symbol': 'X1-DU81-C19E', 'type': 'ASTEROID', 'x': -324, 'y': 214, 'orbitals': []}, {'symbol': 'X1-DU81-B20Z', 'type': 'ASTEROID', 'x': -289, 'y': -183, 'orbitals': []}, {'symbol': 'X1-DU81-Z21D', 'type': 'ASTEROID', 'x': -373, 'y': -43, 'orbitals': []}, {'symbol': 'X1-DU81-D22F', 'type': 'ASTEROID', 'x': -317, 'y': -97, 'orbitals': []}, {'symbol': 'X1-DU81-C23E', 'type': 'ASTEROID', 'x': -176, 'y': -334, 'orbitals': []}, {'symbol': 'X1-DU81-D24A', 'type': 'ASTEROID', 'x': 85, 'y': -332, 'orbitals': []}, {'symbol': 'X1-DU81-E25C', 'type': 'ASTEROID', 'x': 298, 'y': -154, 'orbitals': []}, {'symbol': 'X1-DU81-E26A', 'type': 'ASTEROID', 'x': 252, 'y': -245, 'orbitals': []}, {'symbol': 'X1-DU81-E27Z', 'type': 'ASTEROID', 'x': 178, 'y': -257, 'orbitals': []}, {'symbol': 'X1-DU81-A28A', 'type': 'ASTEROID', 'x': 291, 'y': -197, 'orbitals': []}, {'symbol': 'X1-DU81-Z29F', 'type': 'ASTEROID', 'x': 341, 'y': -45, 'orbitals': []}, {'symbol': 'X1-DU81-X30D', 'type': 'ASTEROID', 'x': 283, 'y': -170, 'orbitals': []}, {'symbol': 'X1-DU81-C31A', 'type': 'ASTEROID', 'x': 348, 'y': -159, 'orbitals': []}, {'symbol': 'X1-DU81-E32X', 'type': 'ASTEROID', 'x': 262, 'y': 243, 'orbitals': []}, {'symbol': 'X1-DU81-D33A', 'type': 'ASTEROID', 'x': 197, 'y': 274, 'orbitals': []}, {'symbol': 'X1-DU81-Z34Z', 'type': 'ASTEROID', 'x': -23, 'y': 311, 'orbitals': []}, {'symbol': 'X1-DU81-D35A', 'type': 'ASTEROID', 'x': -106, 'y': 342, 'orbitals': []}, {'symbol': 'X1-DU81-D36X', 'type': 'FUEL_STATION', 'x': -88, 'y': 181, 'orbitals': []}, {'symbol': 'X1-DU81-Z37C', 'type': 'ASTEROID_BASE', 'x': -189, 'y': 233, 'orbitals': []}, {'symbol': 'X1-DU81-C38D', 'type': 'FUEL_STATION', 'x': 197, 'y': -29, 'orbitals': []}, {'symbol': 'X1-DU81-Z39E', 'type': 'ASTEROID_BASE', 'x': 299, 'y': 7, 'orbitals': []}, {'symbol': 'X1-DU81-XC2X', 'type': 'MOON', 'x': 3, 'y': -17, 'orbitals': [], 'orbits': 'X1-DU81-BX1X'}, {'symbol': 'X1-DU81-BX3F', 'type': 'MOON', 'x': 3, 'y': -17, 'orbitals': [], 'orbits': 'X1-DU81-BX1X'}, {'symbol': 'X1-DU81-CB4E', 'type': 'MOON', 'x': 3, 'y': -17, 'orbitals': [], 'orbits': 'X1-DU81-BX1X'}, {'symbol': 'X1-DU81-ZE5Z', 'type': 'MOON', 'x': 3, 'y': -17, 'orbitals': [], 'orbits': 'X1-DU81-BX1X'}, {'symbol': 'X1-DU81-DZ7C', 'type': 'ORBITAL_STATION', 'x': 8, 'y': -40, 'orbitals': [], 'orbits': 'X1-DU81-AE6C'}, {'symbol': 'X1-DU81-XD8A', 'type': 'ORBITAL_STATION', 'x': 8, 'y': -40, 'orbitals': [], 'orbits': 'X1-DU81-AE6C'}, {'symbol': 'X1-DU81-X10X', 'type': 'ORBITAL_STATION', 'x': -124, 'y': 392, 'orbitals': [], 'orbits': 'X1-DU81-XX9Z'}, {'symbol': 'X1-DU81-A11D', 'type': 'MOON', 'x': -124, 'y': 392, 'orbitals': [], 'orbits': 'X1-DU81-XX9Z'}, {'symbol': 'X1-DU81-A12F', 'type': 'MOON', 'x': -124, 'y': 392, 'orbitals': [], 'orbits': 'X1-DU81-XX9Z'}], 'factions': [], 'constellation': 'Musca', 'name': 'Acamar'}}
# defines the test cases of the fowlings test function (uses parameters)
@pytest.mark.parametrize(
    "response, correct_response_type, correct_response_value",
    [
        (API_AGENT, space_trader_classes.Agent, space_trader_classes.Agent(1, "test1","testtoken", "COSMIC", "X1-FGC2")),
        (ApiError(500, "test1"),  type(None), None),
    ],
    ids=["correct", "API ERROR"],
)

#mocks the the functions call of the tested function
@patch("database_handler.current_reset")
@patch("api_interaction.api_request")

#defines test function
def test_create_agent(mock_api: MagicMock, mock_db: MagicMock, response: dict | ApiError, correct_response_type: type, correct_response_value: space_trader_classes.Agent | None):
    """tests the create Agent function of the API

    Args:
        mock_api (MagicMock): the mocked API interface
        mock_db (MagicMock): mocked Database interface
        response (dict | ApiError): orginal response of the API
        correct_response_type (type): the correct type
        correct_response_value (space_trader_classes.Agent | None): the corrct value
    """
    # Get type of API Response (Exception?) and configures mocks
    if isinstance(response, Exception):
        mock_api.side_effect = response
    else:
        mock_api.return_value = response

    mock_db.return_value = space_trader_classes.SpaceReset(1, "2026-11-01 00:00:00+00", "2026-11-08 13:00:00+00", "v2.3.0")

    # Calls the tested function
    res = api_interaction.create_agent("test1", "asdasdas")

    # check results of the test
    assert isinstance(res, correct_response_type)
    if correct_response_value is None:
        assert res is None
    else:
        assert vars(res) == vars(correct_response_value)

@pytest.mark.parametrize(
    "response, correct_response_type, correct_response_value",
    [
        (API_RESET, space_trader_classes.SpaceReset, space_trader_classes.SpaceReset(None, '2026-12-06','2026-12-13T13:00:00.000Z', 'v2.3.0')),
        (ApiError(500, "test1"),  type(None), None),
    ],
    ids=["correct", "API ERROR"],
)

@patch("api_interaction.api_request")
def test_get_reset_info(mock_api: MagicMock, response: dict | ApiError, correct_response_type: type, correct_response_value: space_trader_classes.SpaceReset | None):
    """function to test the get reset_info function of the API

    Args:
        mock_api (MagicMock): mocked API interface
        response (dict | ApiError): orginal API response
        correct_response_type (type): the correct type
        correct_response_value (space_trader_classes.SpaceReset | None): the corrct value
    """
    # Get type of API Response (Exception?) and configures mocks
    if isinstance(response, Exception):
        mock_api.side_effect = response
    else:
        mock_api.return_value = response

    # Calls the tested function
    res = api_interaction.api_get_reset_info()

    # check results of the test
    assert isinstance(res, correct_response_type)
    if correct_response_value is None:
        assert res is None
    else:
        assert vars(res) == vars(correct_response_value)

@pytest.mark.parametrize(
    "response, correct_response_type, correct_response_value",
    [
        (API_ALL_FACTIONS, list, EXPECTED_FACTIONS),
        (ApiError(500, "test1"),  type(None), None),
    ],
    ids=["correct", "API ERROR"],
)

@patch("database_handler.current_reset")
@patch("api_interaction.api_request")
def test_get_all_factions(mock_api: MagicMock, mock_db: MagicMock, response: dict | ApiError, correct_response_type: type, correct_response_value: list | None):
    """function to test the get_all_factions function of the API

    Args:
        mock_api (MagicMock): mocked API interface
        mock_api (MagicMock): mockes DB interface
        response (dict | ApiError): orginal API response
        correct_response_type (type): the correct type
        correct_response_value (list | None): the corrct value
    """
    if isinstance(response, Exception):
        mock_api.side_effect = response
    else:
        mock_api.return_value = response

    mock_db.return_value = space_trader_classes.SpaceReset(1, "2026-11-01 00:00:00+00", "2026-11-08 13:00:00+00", "v2.3.0")

    res = api_interaction.get_all_factions()

    # check results of the test
    assert isinstance(res, correct_response_type)
    if correct_response_value is None:
        assert res is None
    else:
        assert list(map(vars, res)) == list(map(vars, correct_response_value))


@pytest.mark.parametrize(
    "response, correct_response_type, correct_response_value",
    [
        (API_Waypoint, space_trader_classes.Waypoint, space_trader_classes.Waypoint(1, "X1-DU81-BX1X", "X1-DU81", "GAS_GIANT", 3, -17, "[{'symbol': 'X1-DU81-XC2X'}, {'symbol': 'X1-DU81-BX3F'}, {'symbol': 'X1-DU81-CB4E'}, {'symbol': 'X1-DU81-ZE5Z'}]")),
        (ApiError(500, "test1"), type(None), None),
    ],
    ids=["correct", "API ERROR"],
)

@patch("database_handler.current_reset")
@patch("api_interaction.api_request")
def test_get_waypoint(mock_api: MagicMock, mock_db: MagicMock, response: dict | ApiError, correct_response_type: type, correct_response_value: space_trader_classes.Waypoint | None):
    """function to test the get_waypoint function of the API

    Args:
        mock_api (MagicMock): mocked API interface
        mock_api (MagicMock): mockes DB interface
        response (dict | ApiError): orginal API response
        correct_response_type (type): the correct type
        correct_response_value (space_trader_classes.Waypoint | None): the corrct value
    """
    if isinstance(response, Exception):
        mock_api.side_effect = response
    else:
        mock_api.return_value = response

    mock_db.return_value = space_trader_classes.SpaceReset(1, "2026-11-01 00:00:00+00", "2026-11-08 13:00:00+00", "v2.3.0")

    res = api_interaction.get_waypoint("X1-DU81-BX1X")

    # check results of the test
    assert isinstance(res, correct_response_type)
    if correct_response_value is None:
        assert res is None
    else:
        assert vars(res) == vars(correct_response_value)


@pytest.mark.parametrize(
    "response, correct_response_type, correct_response_value",
    [
        (API_Sytem, space_trader_classes.System, space_trader_classes.System(1, "X1-DU81", "X1", "BLUE_STAR", 2509, -1272)),
        (ApiError(500, "test1"), type(None), None),
    ],
    ids=["correct", "API ERROR"],
)

@patch("database_handler.current_reset")
@patch("api_interaction.api_request")
def test_get_system(mock_api: MagicMock, mock_db: MagicMock, response: dict | ApiError, correct_response_type: type, correct_response_value: space_trader_classes.System | None):
    """function to test the get_system function of the API

    Args:
        mock_api (MagicMock): mocked API interface
        mock_api (MagicMock): mockes DB interface
        response (dict | ApiError): orginal API response
        correct_response_type (type): the correct type
        correct_response_value (space_trader_classes.System | None): the corrct value
    """
    if isinstance(response, Exception):
        mock_api.side_effect = response
    else:
        mock_api.return_value = response

    mock_db.return_value = space_trader_classes.SpaceReset(1, "2026-11-01 00:00:00+00", "2026-11-08 13:00:00+00", "v2.3.0")

    res = api_interaction.get_system("X1-DU81", "Token")

    # check results of the test
    assert isinstance(res, correct_response_type)
    if correct_response_value is None:
        assert res is None
    else:
        assert vars(res) == vars(correct_response_value)