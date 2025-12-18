document.querySelector('#quizForm').addEventListener('submit', function(e) {
    e.preventDefault();

    // ننقل صفحة الhtml بالتاعتنا
    const questions = JSON.parse(document.getElementById('questions-data').textContent);

    // نمشي على كل سؤال
    questions.forEach(q => {

        // نجيب الاختيارات بتاعت السؤال ده
        const options = document.getElementsByName("answer_" + q[0]);

        // نمشي على كل اختيار ونشوف المستخدم اختار إيه
        options.forEach(option => {

            if (option.checked) {
                // لو الاختيار اللي ضغطت عليه هو الصح
                if (option.value === q[6]) {
                    option.parentElement.style.backgroundColor = "lightgreen";
                }
                // لو غلط
                else {
                    option.parentElement.style.backgroundColor = "salmon";
                }
            }

        
        });

    });
});
