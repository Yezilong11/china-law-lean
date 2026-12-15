import ChinaLawFormal.Studies.AdministrativePunishment

/-!
# Concrete scenarios for the administrative-punishment prototype

These are synthetic model checks, not real-case adjudications.  They show that
the proved preconditions are operational: a defective state cannot decide, while
a state satisfying every modelled precondition can decide.
-/

namespace ChinaLawFormal.Studies.AdministrativePunishment.Scenarios

open ChinaLawFormal.Studies.AdministrativePunishment

/-- A case with unclear facts must not reach a decision. -/
def unclearFactsCase : CaseState :=
  { investigated := true, factsClear := false, evidenceSufficient := true,
    noticeGiven := true, statementHeard := true }

example : unclearFactsCase.canDecide = false :=
  unclear_facts_block_decision rfl

example : unclearFactsCase.makeDecision = none := by
  simp [CaseState.makeDecision, unclearFactsCase, CaseState.canDecide,
    CaseState.investigationReady]

/-- A requested hearing that has not been held blocks a decision. -/
def pendingHearingCase : CaseState :=
  { investigated := true, factsClear := true, evidenceSufficient := true,
    noticeGiven := true, statementHeard := true,
    hearingRequired := true, hearingRequested := true, hearingHeld := false }

example : pendingHearingCase.canDecide = false := by
  simp [CaseState.canDecide, CaseState.investigationReady,
    CaseState.noticeReady, CaseState.hearingReady, CaseState.reviewReady,
    pendingHearingCase]

/-- A state satisfying every modelled precondition can decide. -/
def completeCase : CaseState :=
  { investigated := true, factsClear := true, evidenceSufficient := true,
    noticeGiven := true, statementHeard := true,
    hearingRequired := false, legalReviewRequired := false }

example : completeCase.canDecide = true := by
  decide +kernel

example : completeCase.makeDecision = some { completeCase with decisionMade := true } := by
  have h : completeCase.canDecide = true := by decide +kernel
  simp [CaseState.makeDecision, h]

end ChinaLawFormal.Studies.AdministrativePunishment.Scenarios
