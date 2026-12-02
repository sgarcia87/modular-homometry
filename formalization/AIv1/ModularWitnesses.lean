import Mathlib

/-! Direct window-count certificates for the two length-44 witnesses.
    The general mixed-radix catalogue theorem is not claimed here. -/
namespace AIv1.Modular

set_option maxHeartbeats 0
set_option maxRecDepth 8192

abbrev Word := List Nat

def isBinary (w : Word) : Bool := w.all fun a => a == 0 || a == 1

def windowWeights (w : Word) (d : Nat) : List Nat :=
  (List.range (w.length + 1 - d)).map fun i =>
    ((w.drop i).take d).foldl (· + ·) 0

def fullRow (w : Word) (d : Nat) : List Nat :=
  let ws := windowWeights w d
  (List.range (d+1)).map fun k => (ws.filter fun x => x == k).length

def modularRow (m : Nat) (w : Word) (d : Nat) : List Nat :=
  let ws := windowWeights w d
  (List.range m).map fun k => (ws.filter fun x => x % m == k).length

def fullProfile (w : Word) : List (List Nat) :=
  (List.range w.length).map fun d => fullRow w (d+1)

def modularProfile (m : Nat) (w : Word) : List (List Nat) :=
  (List.range w.length).map fun d => modularRow m w (d+1)

def firstRows (k : Nat) (w : Word) : List (List Nat) :=
  (List.range k).map fun d => fullRow w (d+1)

def s3 : Word := [0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,1,1,0,0,1,1,1,1,0,1,1,1]

def t3 : Word := [0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,1,1,1,0,0,1,1,1]

theorem words_3 : s3.length = 44 ∧ t3.length = 44 ∧
    isBinary s3 = true ∧ isBinary t3 = true := by native_decide

theorem mod_equal_3 : modularProfile 3 s3 = modularProfile 3 t3 := by
  native_decide

theorem first_five_equal_3 : firstRows 5 s3 = firstRows 5 t3 := by
  native_decide

theorem sixth_differs_3 : fullRow s3 6 ≠ fullRow t3 6 := by native_decide

theorem not_equicomposable_3 : fullProfile s3 ≠ fullProfile t3 := by
  native_decide

theorem pure_collision_3 : modularProfile 3 s3 = modularProfile 3 t3 ∧
    fullProfile s3 ≠ fullProfile t3 :=
  ⟨mod_equal_3, not_equicomposable_3⟩

def s4 : Word := [0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,1,1,1,0,1,1,1,1,1,1,1,1,1]

def t4 : Word := [0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,0,1,1,1,1]

theorem words_4 : s4.length = 44 ∧ t4.length = 44 ∧
    isBinary s4 = true ∧ isBinary t4 = true := by native_decide

theorem mod_equal_4 : modularProfile 4 s4 = modularProfile 4 t4 := by
  native_decide

theorem first_five_equal_4 : firstRows 5 s4 = firstRows 5 t4 := by
  native_decide

theorem sixth_differs_4 : fullRow s4 6 ≠ fullRow t4 6 := by native_decide

theorem not_equicomposable_4 : fullProfile s4 ≠ fullProfile t4 := by
  native_decide

theorem pure_collision_4 : modularProfile 4 s4 = modularProfile 4 t4 ∧
    fullProfile s4 ≠ fullProfile t4 :=
  ⟨mod_equal_4, not_equicomposable_4⟩

end AIv1.Modular
