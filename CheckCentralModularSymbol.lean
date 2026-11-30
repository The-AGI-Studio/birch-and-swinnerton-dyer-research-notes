import Lean

namespace CentralModularSymbol

set_option maxRecDepth 30720
set_option maxHeartbeats 3000000

def powMod (prime base : Nat) : Nat → Nat → Nat
  | 0, _ => 1
  | fuel + 1, exponent =>
    if exponent = 0 then 1 else
      let half := powMod prime base fuel (exponent / 2)
      let square := half * half % prime
      if exponent % 2 = 0 then square else square * base % prime

def pointIndex (level : Nat) (c d : Int) : Nat :=
  let cMod := (c % (level : Int)).toNat
  let dMod := (d % (level : Int)).toNat
  if cMod = 0 then level else dMod * powMod level cMod 10 (level - 2) % level

/-- Family numbers are reversal, triangle, reflection and T₂ − a₂. -/
def relation (level : Nat) (trace : Int) (row : Nat) : List (Nat × Int) :=
  let symbol := row % (level + 1)
  let (c, d) : Int × Int := if symbol = level then (0, 1) else (1, (symbol : Int))
  let ix := pointIndex level
  match row / (level + 1) with
  | 0 => [(symbol, 1), (ix d (-c), 1)]
  | 1 => [(symbol, 1), (ix d (-c - d), 1), (ix (-c - d) c, 1)]
  | 2 => [(symbol, 1), (ix (-c) d, -1)]
  | _ => [(ix (2*c) d, 1), (ix c (2*d), 1),
          (ix (2*c) (c+d), 1), (ix (c+d) (2*d), 1), (symbol, -trace)]

def traceAtTwo (x2 x1 x0 : Int) : Int :=
  let candidates : List (Int × Int) := [(0, 0), (0, 1), (1, 0), (1, 1)]
  let affine := candidates.filter fun (x, y) =>
    (y*y + y - (x*x*x + x2*x*x + x1*x + x0)) % 2 = 0
  2 - (affine.length : Int)

theorem bothTraces : traceAtTwo 1 (-2) 0 = -2 ∧ traceAtTwo (-1) (-10) (-20) = -2 := by
  decide

/-- Nonzero (row number, integer multiplier) pairs from the denominator-cleared Python certificate. -/
def certificate389 : List (Nat × Int) := [
  (0, 852), (1, 272), (2, 254), (3, 126), (4, -194), (5, -316),
  (6, -324), (7, -84), (8, -264), (9, -144), (10, -228), (11, -316),
  (14, -316), (15, -318), (16, 38), (17, -136), (18, -252), (19, -316),
  (20, -316), (21, -150), (22, -150), (23, -316), (24, -148), (25, -34),
  (26, 76), (27, -156), (28, -156), (29, -316), (30, -168), (33, 126),
  (34, -8), (35, -144), (36, -144), (38, -150), (39, -70), (40, -298),
  (41, -202), (42, -202), (43, -286), (44, -124), (45, -316), (46, -264),
  (47, -272), (48, -8), (49, -156), (50, -156), (51, -156), (52, -316),
  (55, -54), (56, -194), (57, -316), (58, -316), (59, -316), (60, -316),
  (62, -34), (63, -34), (64, -34), (67, 110), (68, 110), (71, -156),
  (73, -44), (74, -140), (75, -140), (76, -140), (77, -140), (78, 84),
  (80, -34), (82, -136), (83, -136), (88, -140), (89, -128), (90, -128),
  (91, -272), (92, -272), (94, -264), (95, -128), (96, -128), (98, -194),
  (101, -144), (102, -144), (107, -316), (109, -252), (110, -264), (112, -84),
  (113, -84), (115, -158), (117, -128), (119, -128), (122, -316), (123, -316),
  (124, -316), (128, -156), (129, 138), (130, 18), (131, 18), (139, -34),
  (144, 110), (145, 110), (149, 38), (150, 38), (151, 38), (152, 38),
  (154, 38), (155, 126), (156, 126), (157, 126), (167, 126), (173, -150),
  (176, -316), (177, -316), (180, -84), (181, -252), (184, -136), (190, 126),
  (193, 126), (195, 254), (197, -156), (198, -198), (200, -58), (201, 94),
  (202, -244), (203, 86), (204, -134), (206, -20), (207, -118), (210, -12),
  (211, -12), (214, -140), (215, -228), (217, -284), (219, -128), (223, -198),
  (224, -308), (226, -144), (227, -316), (230, -316), (231, -198), (236, 38),
  (246, -84), (247, -324), (248, -318), (249, -318), (251, -316), (262, 38),
  (263, 38), (273, -118), (274, -59), (275, -12), (278, 110), (281, -202),
  (283, -144), (292, -140), (302, -128), (308, -318), (310, -324), (317, 38),
  (319, -84), (320, -84), (328, -244), (336, -98), (390, -272), (391, -254),
  (392, -126), (393, 194), (394, 316), (395, 324), (396, 84), (397, 264),
  (398, 284), (399, 228), (400, 316), (403, 316), (404, 318), (405, -38),
  (406, 136), (407, 252), (408, 316), (409, 316), (410, 150), (411, 150),
  (412, 316), (413, 148), (414, 34), (415, 34), (416, 156), (417, 156),
  (418, 316), (419, 316), (422, -126), (423, 8), (424, 144), (425, 144),
  (428, 150), (429, 70), (430, 202), (431, 202), (432, 202), (433, 124),
  (434, 316), (435, 264), (436, 272), (437, -38), (438, 156), (439, 156),
  (440, 156), (441, 316), (445, 194), (446, 316), (447, 316), (448, 316),
  (449, 316), (452, 34), (453, 34), (454, -84), (456, 12), (457, -110),
  (463, 44), (464, 140), (465, 140), (466, 140), (467, 140), (472, 136),
  (478, 128), (479, 128), (480, 128), (481, 272), (484, 128), (485, 128),
  (491, 144), (492, 144), (499, 252), (502, 84), (512, 316), (513, 316),
  (518, 156), (519, -138), (520, -18), (534, -110), (535, -110), (539, -38),
  (540, -38), (541, -38), (544, -38), (545, -126), (546, -126), (557, -126),
  (566, 316), (570, 84), (587, 198), (590, -94), (591, 244), (592, 98),
  (593, 134), (596, 118), (600, 12), (604, 228), (613, 198), (616, 144),
  (620, 316), (636, 84), (637, 324), (638, 318), (652, -38), (653, -38),
  (663, 118), (709, 84), (783, -120), (784, -158), (785, 224), (786, -84),
  (787, 110), (788, -110), (789, -150), (790, 80), (791, -74), (792, -172),
  (793, 148), (794, -34), (795, 20), (796, 112), (797, 24), (798, -84),
  (800, 62), (802, -98), (803, 184), (804, -184), (808, -38), (812, 118),
  (813, -110), (814, 144), (823, 442), (824, -126), (827, 38), (831, -160),
  (856, -96), (1170, -116), (1172, -18), (1173, -138), (1174, 46), (1175, -88),
  (1176, 164), (1177, -90), (1178, 52), (1179, 32), (1180, -88), (1181, 240),
  (1182, -106), (1183, -232), (1184, 122), (1185, 168), (1186, -228), (1187, 8),
  (1188, -6), (1190, 96), (1192, -90), (1193, -8), (1194, 228), (1198, -122),
  (1202, 118), (1203, -12), (1204, -144), (1213, -140), (1214, 12), (1217, 136),
  (1218, -188)
]

def targetScale : Int := 580

theorem certificateShape : certificate389.length = 325 ∧
    (certificate389.all fun (row, weight) => row < 1560 && weight != 0) = true := by
  decide

abbrev SparseRow := List (Nat × Int)

def insertTerm (col : Nat) (weight : Int) : SparseRow → SparseRow
  | [] => if weight = 0 then [] else [(col, weight)]
  | (c, w) :: more =>
    if col < c then (col, weight) :: (c, w) :: more
    else if col = c then
      if weight + w = 0 then more else (c, weight + w) :: more
    else (c, w) :: insertTerm col weight more

def merge : Nat → SparseRow → SparseRow → SparseRow
  | 0, left, right => left ++ right
  | fuel + 1, (i, a) :: rest, (j, b) :: more =>
    if i < j then (i, a) :: merge fuel rest ((j, b) :: more)
    else if j < i then (j, b) :: merge fuel ((i, a) :: rest) more
    else
      let tail := merge fuel rest more
      if a + b = 0 then tail else (i, a + b) :: tail
  | _ + 1, [], right => right
  | _ + 1, left, [] => left

def mergePass : List SparseRow → List SparseRow
  | left :: right :: more =>
    merge (left.length + right.length) left right :: mergePass more
  | tail => tail

def mergeAll : Nat → List SparseRow → SparseRow
  | 0, rows => rows.foldr List.append []
  | _ + 1, [] => []
  | _ + 1, [row] => row
  | fuel + 1, rows => mergeAll fuel (mergePass rows)

def recomposed (level : Nat) (trace : Int) (certificate : List (Nat × Int)) : SparseRow :=
  let rows := certificate.map fun (row, weight) =>
    (relation level trace row).foldl (fun acc (col, term) =>
      insertTerm col (weight * term) acc) []
  mergeAll 10 rows

theorem targetCertificate :
    recomposed 389 (traceAtTwo 1 (-2) 0) certificate389 = [(389, targetScale)] := by
  decide

-- Twice the central-coordinate-one functional of Cycle 35 clears its denominators.
def controlFunctional : Array Int := #[-2, 0, -10, -5, 5, 10, 10, 5, -5, -10, 0, 2]

def evaluate (level : Nat) (trace : Int) (values : Array Int) (row : Nat) : Int :=
  (relation level trace row).foldl (fun total (col, weight) =>
    total + weight * values[col]!) 0

theorem controlAnnihilates : ((List.range 48).all fun row =>
    evaluate 11 (traceAtTwo (-1) (-10) (-20)) controlFunctional row == 0) = true := by
  decide

theorem controlCentralNonzero : controlFunctional[11]! = 2 ∧
    controlFunctional[pointIndex 11 2 1]! = 10 := by
  decide

#print axioms bothTraces
#print axioms certificateShape
#print axioms targetCertificate
#print axioms controlAnnihilates
#print axioms controlCentralNonzero

end CentralModularSymbol
