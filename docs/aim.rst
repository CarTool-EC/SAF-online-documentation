Architecture Implementation Method
==================================

The **eGovERA Architecture Implementation Method (AIM)** is the method this
framework follows to take an interoperable solution from policy objectives to
a solution architecture model. It has two phases:

- **Analysis**, which turns the objectives into requirements expressed as
  Architecture Building Blocks (ABBs);
- **Design**, which turns those ABBs into a solution expressed as Solution
  Building Blocks (SBBs).

Each phase ends with a conformance check of the model, and the two phases are
joined by ABB-to-SBB traceability. :numref:`fig-aim-overview` shows the
method as a whole.

.. figure:: _images/media/aim-overview.svg
   :name: fig-aim-overview
   :width: 100%
   :align: center
   :alt: Overview of the Architecture Implementation Method. Policy objectives
         and Digital Business Capabilities feed the Analysis phase, which
         produces an ABB model and ends with an ABB conformance check. The ABB
         model feeds the Design phase, which produces the solution
         architecture model and ends with an SBB conformance check.
         ABB-to-SBB traceability links the two phases.

   Overview of the Architecture Implementation Method

.. list-table:: The two phases at a glance
   :name: tab-aim-phases
   :header-rows: 1
   :widths: 14 26 30 30

   * - Phase
     - Main inputs
     - Main outputs
     - Tools
   * - Analysis
     - Policy objectives, Digital Business Capabilities, existing services
     - ABB model for each LOST view, traceability to principles and policy,
       ABB conformance report
     - Archi with CarTool, ELAP, Interoperability Architecture Solutions
       Validator
   * - Design
     - Conformant ABB model
     - SBB model, record of design decisions, SBB conformance report
     - Archi with CarTool, ELIS, Interoperability Architecture Solutions
       Validator

.. note::

   Testing, realisation and the composition or integration of the solution
   follow the Design phase but are outside the scope of this framework.

Analysis phase
--------------

**Purpose.** Establish what the solution must achieve, expressed as ABBs in a
common vocabulary that every stakeholder can use and trace back to policy
objectives.

**Inputs**

- Policy objectives and the legal basis of the service
- The Digital Business Capabilities the service must support
- Existing digital public services and solutions to be reused

**Steps**

#. **Identify the Digital Business Capabilities** the solution must support.
#. **Express the requirements as ABBs** for each LOST view (legal,
   organisational, semantic and technical), recording which ABBs each view
   needs to realise the capabilities. Cover all four views, so that no
   interoperability dimension is left out.
#. **Link the ABBs to principles and policy.** Use the Architecture
   Principles viewpoint to connect Digital Business Capabilities, digital
   public services and application services to the principles and policy
   objectives behind them. Principles can be taken from the `European Library
   of Architecture Principles (ELAP) <https://interoperable-europe.ec.europa.eu/collection/common-assessment-method-standards-and-specifications-camss/solution/elap>`__.
#. **Check the conformance of the ABB model.** Run the model through the
   `Interoperability Architecture Solutions Validator
   <https://www.itb.ec.europa.eu/eira/upload>`__ with the ABB validation
   profile, and correct any findings.

**Outputs**

- An ABB model for each LOST view
- Traceability from the ABBs to principles and policy objectives
- An ABB conformance report from the validator

Design phase
------------

**Purpose.** Turn every ABB in the conformant ABB model into one or more
concrete SBBs, so that the solution can be implemented as designed.

**Inputs**

- The conformant ABB model from the Analysis phase

**Steps**

#. **Find candidate SBBs for each ABB.** Candidates can be products, services,
   standards or specifications. Use the `EIRA Library of Interoperability
   Specifications (ELIS) <https://interoperable-europe.ec.europa.eu/solution/elis/about>`__ and the links between ABBs and specifications in
   EIRA.
#. **Select the SBBs and record the decisions,** including the alternatives
   that were considered and why they were rejected.
#. **Link each SBB to the ABB it realises,** so that every design choice can
   be traced back to a requirement.
#. **Check the conformance of the SBB model.** Run the model through the
   Interoperability Architecture Solutions Validator with the eGovERA
   validator rules. These check that the ABBs and SBBs used exist in the
   reference model and that each SBB refers to the ABB it implements.

**Outputs**

- An SBB model linked to the ABB model
- A record of the design decisions
- An SBB conformance report from the validator

.. tip::

   Repeat the conformance check whenever the SBB selection changes. This keeps
   the design aligned with the ABB model and avoids architectural drift.

Traceability between the phases
-------------------------------

Traceability is the rule that joins the two phases: every SBB realises at
least one ABB, and every ABB can be traced to a capability, principle or
policy objective. The validator checks the first part of this chain. The
second part is set up in step 3 of the Analysis phase.

.. seealso::

   - :doc:`tools`, for the Interoperability Architecture Solutions Validator
     and CarTool
   - `Validation, conformance and compliance
     <https://cartool-ec.github.io/online-documentation/validation-conformance-compliance-testing.html>`__
     in the EIRA & eGovERA specification
