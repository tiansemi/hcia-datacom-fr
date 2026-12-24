---
id: HUA-HCIA-DC-034
title: "Static Routes"
official_title: "Static Routes"
course_unit: "3.2.3"
category: "Huawei HCIA-Datacom Topic"
domain: "Datacom"
vendor: "Huawei"
certification: "HCIA-Datacom"
version: "V2.0"
difficulty: "intermediate"
status: "draft"
author: "MOULO OHOLO Jean Noel"
reviewed: false
created: 2026-08-11
updated: 2026-08-11
source: "HCIA-Datacom V2.0 Training Material"
source_pages: "PDF 427-432"
source_lab:
  - "HCIA-Datacom V2.0 Lab Guide.pdf, pages PDF 79-94"
tags: [huawei, hcia, datacom, static-route, default-route, next-hop, return-route]
prerequisites:
  - "[[Direct Routes]]"
related:
  - "[[Advanced Routing Features]]"
lab_required: true
publication_status: "not-started"
site_url:
---

# Routes statiques (Static Routes)

## Quand utiliser une route statique

Une route statique est créée manuellement. Elle consomme peu de ressources et convient aux topologies petites et stables, mais elle ne s'adapte pas seule à un changement de chemin.

![Une route dans chaque sens pour une communication bidirectionnelle](<../../../assets/diagrammes/03 IP Technology Basics/static-route-round-trip-fr.svg>)

Chaque routeur du trajet doit connaître la destination suivante, et le trafic retour doit disposer de ses propres routes. Ajouter uniquement la route aller ne suffit pas.

## Syntaxe Huawei

```text
[Huawei] ip route-static ip-address { mask | mask-length } nexthop-address
[Huawei] ip route-static ip-address { mask | mask-length } interface-type interface-number
[Huawei] ip route-static ip-address { mask | mask-length } interface-type interface-number [ nexthop-address ]
```

- sur une interface point à point, l'interface de sortie peut suffire ;
- sur Ethernet ou une interface VT, Huawei demande de spécifier le prochain saut ;
- fournir interface et next hop lève toute ambiguïté lorsque le contexte le justifie.

Exemple :

```text
[RTA] ip route-static 20.1.1.0 255.255.255.0 10.0.0.2
```

La route n'est installée que si son prochain saut est joignable et si elle constitue la route optimale pour cette destination.

## Route par défaut

`0.0.0.0/0` correspond à toutes les adresses, mais c'est le préfixe le moins précis. Elle n'est utilisée que si aucune route plus spécifique ne correspond.

```text
[RTA] ip route-static 0.0.0.0 0 1.2.3.254
```

Elle est typiquement placée sur un équipement de sortie d'entreprise vers un fournisseur ou sur un équipement d'extrémité qui ne possède qu'une seule issue.

## Vérifications indispensables

```text
<R1> display ip interface brief
<R1> display ip routing-table
<R1> display ip routing-table protocol static
<R1> ping -a 10.0.2.2 10.0.1.1
<R1> tracert -a 10.0.2.2 10.0.1.1
```

Spécifier l'adresse source dans `ping -a` teste explicitement le retour vers le réseau choisi. Un ping sans source peut sélectionner l'adresse de l'interface de sortie et masquer l'absence d'une route retour vers une loopback.

## Troubleshooting

| Symptôme | Cause probable | Action |
| --- | --- | --- |
| Route configurée mais absente | Next hop non joignable | Vérifier route directe et état de lien |
| Ping aller sans réponse | Route retour absente | Inspecter la table du destinataire et des sauts retour |
| Mauvaise route utilisée | Une route plus spécifique existe | Appliquer le longest prefix match |
| Route par défaut ignorée | Une entrée plus précise correspond | Comportement normal ; examiner cette entrée |
| Ping non sourcé réussi, sourcé échoue | Retour absent vers l'adresse source choisie | Ajouter ou corriger la route retour |
