Model Creation Supporting Tools
===============================

Model Creation Tools
--------------------

Effective application of EIRA and eGovERA relies on appropriate tooling to
support modelling, collaboration, and reuse. A set of complementary tools –
**Archi**, **coArchi**, and the **Cartography Tool (CarTool)** – provides a
practical environment for developing, managing, and sharing architecture
models aligned with European interoperability standards.

.. seealso::

   :ref:`appendices:Useful links` for links to access the tools mentioned in
   this chapter.

The Tool Ecosystem
~~~~~~~~~~~~~~~~~~

No single tool covers the whole work of an architect. Models are created in
Archi, enriched with EIRA and eGovERA content through CarTool, and checked
for conformance in the Interoperability Test Bed. When several architects
work on the same model, it can also be shared through coArchi. :numref:`fig-tool-ecosystem` gives an overview of
how these tools fit together across the Analysis and Design phases, and which
activities fall outside the scope of the framework.

.. figure:: _images/media/fig22-tool-ecosystem.png
   :name: fig-tool-ecosystem
   :width: 100%
   :align: center
   :alt: The EIRA and eGovERA tool ecosystem: Archi for ArchiMate modelling,
         the CarTool plugin for applying EIRA and eGovERA and managing ABBs and
         SBBs, coArchi for collaborative modelling through a shared Git
         repository, and the Interoperability Test Bed with the
         Interoperability Architecture Solutions Validator for ABB and SBB
         model validation. Implementation-stage testing is shown as outside
         the framework's scope.

   Modelling and Conformance Tool Ecosystem for EIRA and eGovERA

The table below summarises the role of each tool in the ecosystem:

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Tool
     - Role in the ecosystem
   * - `Archi <https://www.archimatetool.com/>`__
     - The open-source ArchiMate® modelling tool in which models are built.
   * - `CarTool <https://interoperable-europe.ec.europa.eu/collection/european-interoperability-reference-architecture-eira/solution/cartography-tool>`__
     - An Archi plugin; the main instrument for EIRA and eGovERA modelling.
       It applies the EIRA viewpoints, manages ABBs, SBBs and their
       metadata, gives access to ELIS and ELAP, and supports the modelling
       of interventions with ABB-to-SBB traceability.
   * - `coArchi <https://github.com/archimatetool/archi-modelrepository-plugin>`__
     - Lets several architects work on the same model through a shared Git
       repository, including offline work and conflict resolution.
   * - `Interoperability Test Bed <https://interoperable-europe.ec.europa.eu/collection/interoperability-test-bed-repository/solution/interoperability-test-bed>`__
     - Hosts the `Interoperability Architecture Solutions Validator
       <https://www.itb.ec.europa.eu/eira/upload>`__, which
       checks models against validation profiles using XML Schema for
       structure and Schematron for semantic rules. ABB validation applies
       in the Analysis phase and SBB validation in the Design phase.

The results of validation feed back into the refinement of specifications.
Conformance testing, data validation, API and integration testing and
procurement support become relevant once solution components are built and
deployed; they are outside the architecture-focused scope of this framework.

Taken together, these tools form an integrated ecosystem that supports
modelling, collaboration, and reuse within the EIRA and eGovERA context.
Their combined use enables more structured and consistent architecture
development.

.. important::

   The effectiveness of the ecosystem depends on the organisation's
   maturity, the users' skills and clear governance. Successful adoption
   depends on organisational maturity, user capability, and the
   establishment of clear governance practices.

Archi Modelling Tool
~~~~~~~~~~~~~~~~~~~~

Archi is an open-source ArchiMate® modelling toolkit designed to support
enterprise architects across different levels of expertise. It offers a
free, cross-platform solution that operates on **Windows, macOS, and
Linux**, making it accessible across diverse organisational environments.
Its functionality supports both structured modelling and early-stage
conceptual work.

.. rubric:: Usability and modelling efficiency

Several features enhance its usability and modelling efficiency:

- **Magic Connector** – enables automatic creation of valid relationships
  between elements, reducing modelling errors and improving consistency.
- **User-defined properties and custom colour schemes** – allow adaptation
  to organisational standards and improve readability.
- **Tailored views and viewpoints** – support communication with different
  stakeholder groups, ensuring that complex architectures can be presented
  in a targeted and understandable way.

.. rubric:: Learning and analysis

In addition, Archi includes tools that support both learning and analysis:

- **Hints View** – provides contextual explanations of modelling elements
  and relationships, which is particularly useful for less experienced
  users.
- **Visualiser** – offers a radial-tree representation of relationships
  between elements, enabling architects to explore dependencies and impacts
  more effectively.

.. rubric:: Early design stages

- **Sketch View** – provides a flexible, informal space for brainstorming.
- **Canvas Modelling Toolkit** – allows the creation of reusable templates
  that support collaborative or pre-design activities.

.. seealso::

   Archi can be downloaded and installed from the `Archi website
   <https://www.archimatetool.com/>`__, which also offers the user guide.
   All links in this chapter are also listed in
   :ref:`appendices:Useful links`.

coArchi
~~~~~~~

coArchi extends Archi by enabling shared model development through a
repository-based approach. It supports versioning and distributed
collaboration by integrating with a **Git-based repository**. This allows
multiple contributors to work on the same model while maintaining
traceability of changes.

.. rubric:: Typical workflow

#. Setting up a repository.
#. Cloning it locally.
#. Creating or updating models within that environment.
#. Committing changes locally.
#. Publishing them later to the shared repository.

In cases where multiple users modify the same elements, coArchi provides
**conflict resolution** mechanisms to reconcile differences.

This approach supports both offline work and controlled synchronisation,
which is particularly relevant in distributed or multi-organisational
contexts.

.. seealso::

   coArchi is installed from the `Archi plug-ins page <https://www.archimatetool.com/plugins/>`__.
   Its source code and documentation are on `GitHub
   <https://github.com/archimatetool/archi-modelrepository-plugin>`__.

Cartography Tool (CarTool)
~~~~~~~~~~~~~~~~~~~~~~~~~~

The Cartography Tool (CarTool) is a specialised open-source plugin for the
Archi modelling tool. It is designed to operationalise the European
Interoperability Reference Architecture (EIRA) within enterprise
architecture practice, providing first-class support for the EIRA and
eGovERA modelling vocabulary, artefact structures, and viewpoints.

As a plugin, CarTool extends Archi with EIRA-specific capabilities, enabling
architects to create, navigate, and manage models that conform to the EIRA
structure. It introduces direct support for:

- **Architecture Building Blocks (ABBs)** – the abstract, reusable
  capability elements defined by EIRA;
- **Solution Building Blocks (SBBs)** – their concrete instantiation within
  specific solutions or Solution Architecture Templates (SATs).

.. seealso::

   - `CarTool on the Interoperable Europe Portal <https://interoperable-europe.ec.europa.eu/collection/european-interoperability-reference-architecture-eira/solution/cartography-tool>`__, for the
     latest release
   - The `CarTool user guide (PDF)
     <https://cartool-ec.github.io/CarTool/CarTool%20v6.1.0.%20Userguide_v1.00.pdf>`__, for installation and usage

.. rubric:: Purpose

The primary purpose of CarTool is to serve as the principal modelling
instrument through which EIRA and eGovERA are applied in practice. It meets
the demand from Member States and European Institutions for a tool with
which architects can model solutions in conformance with EIRA as a standard
reference architecture and implement National or domain-specific
Cartographies following the EIRA and eGovERA structure.

.. rubric:: Architectural Challenges solved by CarTool

CarTool directly addresses the following architectural challenges:

- **Lack of modelling standardisation** – Without a structured tool,
  modelling of ABBs and SBBs tends to diverge in notation, attribute
  completeness, and structural conventions. CarTool enforces EIRA-defined
  metadata schemas and artefact conventions, ensuring consistent
  architectural expression.
- **Inconsistency across LOST views** – EIRA organises building blocks
  across Legal, Organisational, Semantic, and Technical views. CarTool
  enables architects to navigate and populate these views in a structured
  manner, ensuring building blocks are positioned in the correct
  interoperability layer and that cross-view dependencies are made
  explicit.
- **Difficulty in aligning with EIRA** – CarTool simplifies the complexity
  of EIRA by providing in-tool access to EIRA views, building block
  documentation, the `EIRA Library of Interoperability Specifications
  (ELIS) <https://interoperable-europe.ec.europa.eu/solution/elis/about>`__, and the `European Library of Architecture
  Principles (ELAP) <https://interoperable-europe.ec.europa.eu/collection/common-assessment-method-standards-and-specifications-camss/solution/elap>`__.
- **Challenges in reuse and governance** – CarTool enables reuse by
  suggesting existing SBBs when modelling new solutions, reducing
  duplication and improving architectural governance.

.. rubric:: Capabilities

CarTool provides the following high-level architectural capabilities:

- **EIRA viewpoint and structural support** – Renders the full EIRA view
  structure across the Legal, Organisational, Semantic,
  Technical-Application, and Technical-Infrastructure views, supporting
  both analysis and design activities.
- **ABB and SBB management** – Enables structured management of ABBs and
  their instantiation as SBBs, automatically pre-populating required EIRA
  metadata attributes and providing auto-completion suggestions from the
  `European Interoperability Cartography
  <https://interoperable-europe.ec.europa.eu/collection/interoperability-architecture-solutions/solution/european-interoperability-cartography-eic>`__.
- **Access to interoperability specifications and architecture
  principles** – Integrates ELIS and ELAP, allowing standards and
  architecture principles to be browsed and applied directly within
  solution and SAT models.

.. rubric:: Intervention Support

Within the eGovERA Model, CarTool provides specific support across the
architecture phases of an intervention:

- **Modelling interventions aligned with EIRA and eGovERA** – Supports the
  creation of solution models and SATs grounded in the eGovERA Reference
  Architecture.
- **Mapping ABBs to SBBs** – Enforces EIRA metadata population and records
  ABB-to-SBB traceability, ensuring every solution component is traceable
  to an identified capability requirement.
- **Evolution and impact analysis** – The automatic update mechanism and
  Cartography synchronisation capabilities support the management of EIRA
  version changes. For example, the tabular query facility enables
  architects to identify all solutions and SBBs affected by a change to a
  given ABB or interoperability layer.
- **Consistency across multiple interventions** – Enforces a consistent
  modelling baseline through EIRA version control, reducing fragmentation
  across parallel intervention models.

Test and Conformance Using Interoperability Test Bed
----------------------------------------------------

Overview of the Interoperability Test Bed
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The `Interoperability Test Bed <https://interoperable-europe.ec.europa.eu/collection/interoperability-test-bed-repository/solution/interoperability-test-bed>`__ is an online, intuitive, and self-service
platform for conformance testing of IT systems and artefacts against
semantic and technical specifications.

**Provided by**
   The European Commission through DG DIGIT. It is based on the Generic
   Interoperability Test Bed (GITB) standards and software stack, ensuring
   alignment with European and international interoperability practices.

**Deployment**
   The platform is available both as a centrally managed service and as
   self-hosted software, allowing organisations to adapt its deployment to
   their governance, operational, and infrastructure requirements.

**Users**
   Its adoption spans European institutions, public administrations,
   international organisations, academia, and industry, reflecting its role
   as a shared interoperability testing capability across ecosystems.

**Types of testing**
   The platform supports both formal conformance testing and lightweight
   validation services, enabling its use across different levels of
   maturity, from early architecture validation to operational system
   testing.

Purpose and Role in EIRA/eGovERA
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The effective application of EIRA and eGovERA requires not only the creation
of architecture models, but also their systematic validation against the
rules, structures, and interoperability principles defined by the reference
architecture (EIRA). In this context, the Interoperability Test Bed provides
the main testing and validation environment used to assess the consistency
and conformance of artefacts produced during architecture development.

Within the scope of this Solution Architecture Framework, its primary role is
to support the validation of analysis and design models, ensuring that the
architecture remains aligned with EIRA and eGovERA guidance before any
implementation takes place. This position is consistent with the lifecycle
described in this document, where testing supports the analysis and design
phases through model validation, while implementation interoperability
testing belongs to later phases that are outside the scope of EIRA and
eGovERA.

Role in Analysis and Design Phases
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Within the eGovERA methodology, the Interoperability Test Bed is primarily
used to validate architecture models rather than executable systems.

**Analysis phase – validating ABBs**
   It supports the validation of Architecture Building Blocks (ABBs), their
   representation, properties, and their relationships across the LOST
   views. This ensures that requirements are complete, consistently
   modelled, and aligned with EIRA/eGovERA principles.

**Design phase – validating SBBs**
   The Test Bed supports the validation of Solution Building Blocks (SBBs),
   including their correct identification and properties, their
   relationships with other solution elements, and their traceability to
   the ABBs defined in the analysis phase. In this context, validation
   ensures that the architecture model is not only structurally correct,
   but also coherent and ready for implementation.

The objective of these activities is to confirm that:

- the model is complete;
- all relevant EIRA/eGovERA aspects are covered;
- traceability between requirements and solutions is preserved.

This reduces the risk of inconsistencies propagating into later stages of
the lifecycle.

Interoperability Architecture Solutions Validator and Model Conformance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A central mechanism for validation is the `Interoperability Architecture
Solutions Validator <https://www.itb.ec.europa.eu/eira/upload>`__, provided within the Interoperability
Test Bed. The
Interoperability Architecture Solutions Validator enables the verification
of EIRA and eGovERA models against predefined validation profiles, ensuring
that they conform to expected modelling conventions and architectural rules.

The validation process combines structural and semantic checks:

.. list-table::
   :header-rows: 1
   :widths: 20 25 55

   * - Check
     - Technology
     - What it verifies
   * - **Structural validation**
     - XML Schema
     - That the model follows the required format and structure.
   * - **Semantic validation**
     - Schematron rules
     - That elements, relationships, and modelling patterns are used in
       accordance with EIRA and eGovERA specifications.

Through this process, the validator ensures that:

- all relevant interoperability perspectives are addressed;
- modelling rules are consistently applied;
- traceability between requirements and solution elements is preserved.

This contributes to making architecture models **machine-readable,
verifiable, and reusable**.

.. seealso::

   - `Interoperability Architecture Solutions Validator
     <https://www.itb.ec.europa.eu/eira/upload>`__, to upload and validate a model
   - `Test Bed guide on governance interoperability design and conformance
     testing <https://www.itb.ec.europa.eu/docs/guides/latest/governanceInteroperability/index.html>`__, which describes how the validator works

Role in Specification Development and Refinement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Beyond model validation, the Interoperability Test Bed supports the
development and refinement of interoperability specifications. By enabling
specifications to be tested through executable validation logic and test
scenarios, it allows architects and stakeholders to verify their clarity,
completeness, and applicability.

This capability is particularly relevant in the eGovERA context, where
architectures rely on reusable standards, interoperability enablers, and
shared specifications. The ability to test and refine these specifications
contributes to improving their quality and ensuring that they can be
effectively implemented in practice.

In this way, the Test Bed supports a feedback loop between:

   **architecture definition** → **specification refinement** →
   **implementation readiness**

Additional Capabilities and Use Cases
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In addition to its role in architecture validation, the Interoperability
Test Bed provides a broad set of capabilities supporting the lifecycle of
interoperable solutions:

- **Formal conformance testing.**
- **Data validation.**
- **Integration testing.**
- **Testing during solution development**, such as validating APIs,
  messages, and data exchanges.
- **Public procurement support** – verifying that proposed solutions comply
  with defined requirements and specifications.
- **Data quality assurance** – validating that exchanged data is complete,
  consistent, and correctly structured.

These capabilities extend the role of the Test Bed beyond architecture
modelling, supporting the transition from design to implementation and
operation while maintaining alignment with interoperability standards.

Scope within EIRA/eGovERA
~~~~~~~~~~~~~~~~~~~~~~~~~

It is important to distinguish between the use of the Interoperability Test
Bed within the scope of eGovERA and its broader use in the implementation
lifecycle.

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Within the scope of this framework
     - Outside this scope
   * - The Test Bed is used to validate analysis and design models,
       ensuring that Architecture Building Blocks and Solution Building
       Blocks are correctly defined, related, and aligned with EIRA and
       eGovERA specifications.
     - The same platform supports testing of implemented systems, including
       API validation, system integration testing, and operational
       interoperability testing. These activities become relevant once
       solution components have been realised and deployed and therefore
       fall outside the architecture-focused scope of this document.

Support Ecosystem and Lifecycle Integration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Interoperability Test Bed is supported by a comprehensive ecosystem that
includes documentation, tutorials, technical support, and regular updates.
This ecosystem enables organisations to adopt and use the platform
effectively across different stages of maturity.

Within the lifecycle defined in this document, the Test Bed plays a **dual
role**:

#. It acts as a validation environment for architecture artefacts during the
   analysis and design phases.
#. It is part of a broader interoperability testing ecosystem supporting
   later stages of solution development.

This ensures continuity from architecture validation to solution
implementation, while maintaining a clear distinction between activities
that fall within the scope of eGovERA and those that belong to subsequent
implementation phases.
