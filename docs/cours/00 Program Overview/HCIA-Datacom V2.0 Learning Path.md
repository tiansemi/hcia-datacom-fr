---
id: HUA-HCIA-DC-OVERVIEW-001
title: "HCIA-Datacom V2.0 Learning Path"
official_title: "HCIA-Datacom V2.0 Training Content"
category: "Huawei HCIA-Datacom Program Overview"
domain: "Datacom"
vendor: "Huawei"
certification: "HCIA-Datacom"
version: "V2.0"
difficulty: "beginner"
status: "draft"
author: "MOULO OHOLO Jean Noel"
reviewed: false
created: 2026-07-06
updated: 2026-08-11
module: "00 Program Overview"
type: "learning-path"
source: "HCIA-Datacom V2.0 Training Material and Lab Guide"
source_pages: "Training PDF 1-1117; Lab Guide PDF 14-270"
tags: [huawei, hcia, datacom, learning-path, study-plan]
publication_status: "not-started"
site_url:
---

# Parcours d’apprentissage HCIA-Datacom V2.0

## Finalité du parcours

HCIA-Datacom V2.0 construit une compréhension progressive des réseaux de données : partir de la communication et des équipements, comprendre Ethernet et IP, ajouter les services et la sécurité, puis exploiter et intégrer ces technologies dans un réseau de campus.

![Progression des huit domaines HCIA-Datacom vers le campus intégré](<../../assets/diagrammes/00 Program Overview/hcia-datacom-learning-path-fr.svg>)

## Les huit domaines officiels

| Ordre | Domaine | Pages Training PDF | Résultat attendu |
| --- | --- | --- | --- |
| 1 | [Data Communication Network Basics](<../01 Data Communication Network Basics/Home.md>) | 1–151 | expliquer une communication, ses équipements, ses modèles et l’usage de VRP |
| 2 | [Ethernet Technology Basics](<../02 Ethernet Technology Basics/Home.md>) | 153–333 | construire un LAN commuté avec VLAN, STP et agrégation de liens |
| 3 | [IP Technology Basics](<../03 IP Technology Basics/Home.md>) | 335–560 | adresser, sous-réseauter et router en IPv4/IPv6 avec DHCP et OSPF |
| 4 | [Network Security and Services](<../04 Network Security and Services/Home.md>) | 562–736 | appliquer ACL, AAA, services d’administration et NAT |
| 5 | [Data Center Network Basics](<../05 Data Center Network Basics/Home.md>) | 738–780 | distinguer les évolutions et architectures générales des DCN |
| 6 | [WLAN Technology Basics](<../06 WLAN Technology Basics/Home.md>) | 782–931 | comprendre 802.11, les architectures WLAN et déployer un service Fit AP |
| 7 | [Network O&M and Troubleshooting](<../07 Network O&M and Troubleshooting/Home.md>) | 937–1078 | superviser, automatiser et dépanner avec une méthode fondée sur les preuves |
| 8 | [Typical Campus Networking Solution](<../08 Typical Campus Networking Solution/Home.md>) | 1080–1117 | assembler les technologies dans un projet de campus cohérent |

Les numéros de pages sont ceux du PDF officiel 2026. Quelques pages de transition séparent les unités.

## Logique de progression

### 1. Comprendre avant de configurer

Le premier domaine établit le vocabulaire : information, données, protocoles, encapsulation, topologies, équipements et système d’exploitation réseau. Sans cette base, une commande reste difficile à interpréter ou à dépanner.

### 2. Construire le transport local

Ethernet introduit la trame, l’apprentissage MAC et la commutation. Les VLAN créent des domaines logiques, STP évite les boucles et Eth-Trunk apporte capacité et résilience.

### 3. Relier les réseaux

IPv4/IPv6, ICMP, DHCP, routes directes et statiques, puis OSPF permettent d’aller au-delà du LAN. Le sous-réseautage est une dépendance forte pour le routage, les ACL et le dépannage.

### 4. Contrôler et fournir des services

ACL et AAA traitent respectivement le filtrage et le contrôle d’accès. SSH fournit l’administration distante protégée ; NAT traduit les adresses aux frontières. FTP et Telnet sont étudiés pour comprendre leur fonctionnement et leurs limites, pas comme choix de production recommandés.

### 5. Élargir l’architecture

Les notions de data center et de WLAN montrent deux environnements spécifiques. Le WLAN réutilise directement VLAN, DHCP, routage et sécurité : il ne doit donc pas être étudié isolément.

### 6. Exploiter puis intégrer

SNMP, NETCONF, RESTCONF, Paramiko et la méthode de troubleshooting préparent l’exploitation. Le dernier domaine et le lab de campus valident la capacité à assembler le tout dans un même système.

## Articulation avec les 17 labs

| Étape pratique | Labs officiels |
| --- | --- |
| Prise en main | 01 — opérations de base |
| LAN Ethernet | 02 — VLAN, 03 — STP, 04 — agrégation |
| Routage et adressage | 05 — routes directes, 06 — statiques, 07 — autoconfiguration, 08 — OSPF, 09 — IPv6 |
| Sécurité et services | 10 — ACL, 11 — fichiers, 12 — accès distant, 13 — NAT |
| WLAN et automatisation | 14 — WAC + Fit AP, 15 — Paramiko optionnel |
| Intégration | 16 — dépannage, 17 — déploiement de campus |

Accès : [09 Labs](<../09 Labs/Home.md>).

## Jalons de maîtrise

- **Fondations acquises** : expliquer l’encapsulation et lire une configuration VRP simple.
- **LAN opérationnel** : prédire le comportement MAC/VLAN/STP et vérifier un Eth-Trunk.
- **IP opérationnel** : calculer un sous-réseau, lire une table de routage et diagnostiquer DHCP/OSPF.
- **Services maîtrisés** : expliquer l’ordre ACL, le modèle AAA, le rôle de SSH et les effets du NAT.
- **Campus intégré** : suivre le chemin d’un paquet filaire ou WLAN de bout en bout et localiser une rupture.
- **Exploitation maîtrisée** : choisir les bonnes preuves avant de modifier une configuration.

## Références

- Huawei, *HCIA-Datacom V2.0 Training Material*, unités officielles des pages PDF 1 à 1117.
- Huawei, *HCIA-Datacom V2.0 Lab Guide*, labs 01 à 17, pages PDF 14 à 270.
