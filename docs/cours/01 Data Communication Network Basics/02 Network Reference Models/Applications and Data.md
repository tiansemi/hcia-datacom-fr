---
id: HUA-HCIA-DC-005
title: Applications and Data
official_title: Applications and Data
course_unit: 1.2.1
category: Huawei HCIA-Datacom Topic
domain: Datacom
vendor: Huawei
certification: HCIA-Datacom
version: V2.0
difficulty: beginner
status: reviewed
author: MOULO OHOLO Jean Noel
reviewed: true
created: 2026-07-13
updated: 2026-08-10
source: HCIA-Datacom V2.0 Training Material
source_pages: PDF 46-52
tags:
  - huawei
  - hcia
  - datacom
  - applications
  - information
  - data
prerequisites:
  - "[[01 Data Communication Network Basics/Data Communication Process]]"
related:
  - "[[Network Reference Models and Standard Protocols]]"
  - "[[02 Network Reference Models/Data Communication Process]]"
lab_required: false
publication_status: generated
site_url: https://tiansemi.github.io/apprentissage/reseaux/hcia-datacom-applications-donnees
---

# Applications et données (Applications and Data)

## Place dans le cours

L'unité **1.2.1 Applications and Data** ouvre le cours Huawei consacré aux modèles de référence réseau. Elle pose la question de départ : avant d'étudier les couches, les protocoles et l'encapsulation, **qu'est-ce qui doit réellement être transporté sur le réseau ?**

L'objectif officiel couvert ici est de comprendre la définition des données et le principe général de leur transmission. Les modèles de référence, les protocoles standards, l'encapsulation et la décapsulation seront traités dans les unités suivantes.

## Des besoins humains aux applications

Les applications répondent à différents besoins humains. Huawei prend notamment comme exemples :

- la navigation web ;
- le jeu en ligne ;
- la diffusion de vidéos.

L'utilisation d'une application génère de l'**information**. Cette information peut prendre plusieurs formes : texte, image, son ou vidéo.

![Trois usages d'applications : navigation web, jeu en ligne et vidéo en streaming](<../../../assets/diagrammes/01 Data Communication Network Basics/applications-human-needs-triptych-light.webp>)

## De l'information aux données

Dans le domaine informatique, Huawei présente les **données** comme le support de l'information. Un ordinateur traite des données numériques composées de `0` et de `1`, mais il n'interprète pas directement les formes d'information utilisées par l'humain.

Inversement, les données doivent être converties sous une forme compréhensible par l'être humain.

Huawei distingue deux opérations :

| Opération                    | Sens dans le cours Huawei                                                         | Exemple simple                                                     |
| ---------------------------- | --------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| **Génération des données**   | l'information est représentée sous une forme que l'ordinateur peut traiter        | le texte saisi dans un navigateur est encodé en données numériques |
| **Transmission des données** | les données produites par une application sont transportées entre des équipements | une requête web est envoyée du poste client vers un serveur        |

Il faut donc éviter de confondre les deux notions : l'**information** correspond au contenu et au sens ; les **données** correspondent à sa représentation exploitable par le système informatique.

## Transmission de bout en bout

La plupart des applications doivent transmettre leurs données entre plusieurs équipements. Huawei utilise l'exemple d'un **client web** qui envoie des données à un **serveur web**.

![Transmission de données entre un client web et un serveur web](<../../../assets/diagrammes/01 Data Communication Network Basics/web-data-transmission-path-fr-3d.webp>)

Le trajet fait intervenir plusieurs modules et équipements :

| Élément | Rôle dans le trajet présenté |
| --- | --- |
| Navigateur web | produit la demande du client et présente l'information reçue |
| Pile TCP/IP du client | applique les protocoles nécessaires à la communication |
| Pilote de la carte réseau | relie le traitement logiciel à l'interface réseau du poste |
| Switchs | transfèrent les données sur les réseaux locaux traversés |
| Routeurs | acheminent les données entre des réseaux différents |
| Pile TCP/IP du serveur | reçoit et traite les données destinées au serveur |
| Programme serveur web | interprète la demande et produit la réponse applicative |

Cette vue reste volontairement globale. Le cours détaillera ensuite comment les modèles de référence attribuent une responsabilité à chaque couche et comment les protocoles coopèrent pendant la transmission.

## Lecture du processus étape par étape

1. L'utilisateur exprime un besoin au moyen du navigateur.
2. Le navigateur génère les données correspondant à la demande.
3. La pile TCP/IP et le pilote de la carte réseau préparent leur transmission.
4. Les switchs et les routeurs transfèrent les données dans le réseau intermédiaire.
5. Le pilote et la pile TCP/IP du serveur remettent les données au programme serveur web.
6. Le serveur interprète la demande et génère une réponse.
7. Le processus inverse permet au navigateur de restituer une information compréhensible à l'utilisateur.

## Point de vue de l'ingénieur réseau

Huawei insiste sur le **processus de transmission de bout en bout**. L'ingénieur réseau ne doit pas observer uniquement un câble, un switch ou un routeur isolé : il doit comprendre la chaîne complète qui relie l'application cliente à l'application serveur.

La première compétence recherchée est de savoir identifier :

- les deux extrémités de la communication ;
- les applications qui produisent ou consomment les données ;
- les modules réseau présents sur les extrémités ;
- les équipements intermédiaires qui assurent le transfert.
