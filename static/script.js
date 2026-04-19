/* ============================
   STUDENT RESULT PORTAL — JS
   ============================ */


function fillForm(roll, mother) {
  const rollInput = document.getElementById('rollNo');
  const motherInput = document.getElementById('motherName');
  if (rollInput) rollInput.value = roll;
  if (motherInput) motherInput.value = mother;
}