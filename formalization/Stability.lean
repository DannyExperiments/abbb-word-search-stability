import Std

namespace ABBB

/-- Integer score/coboundary inequality after summing the local certificate. -/
theorem window_sum (D O J area : Int) (hD : 0 < D)
    (cert : D * (35*O + 20*J) ≤ 224*D*area) :
    35*O + 20*J ≤ 224*area := by
  have eq : 224*D*area = D*(224*area) := by grind
  rw [eq] at cert
  exact Int.le_of_mul_le_mul_left cert hD

/-- From the foreign-density bound to its total-variation allowance. -/
theorem foreign_component (c f : Rat)
    (payment : c + (4/7)*f ≤ 8/5) :
    f ≤ (14/5)*(1-(5/8)*c) := by grind

/-- Ferudun's binary upper bound after changing every foreign letter to A. -/
theorem missing_B (c b : Rat)
    (binary : 7*c+4*(1-b) ≤ 12) :
    4/5-b ≤ (14/5)*(1-(5/8)*c) := by grind

#print axioms window_sum
#print axioms foreign_component
#print axioms missing_B
end ABBB
