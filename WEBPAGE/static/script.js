document.addEventListener('DOMContentLoaded', function() {
    const uploadForm = document.getElementById('upload-form');
    
    uploadForm.addEventListener('submit', function(event) {
        event.preventDefault();

        const formData = new FormData(uploadForm);

        fetch('/upload', {
            method: 'POST',
            body: formData
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok.');
            }
            return response.json();
        })
        .then(data => {
            // Populate the result div with detection info
            const resultDiv = document.getElementById('result');
            resultDiv.innerHTML = `
                <p><strong>Tumor Type:</strong> ${data.folder_name}</p>
                <p><strong>Match Score:</strong> ${data.score}%</p>
                <img src="${data.uploaded_image}" alt="Uploaded Image">
                <img src="${data.detected_image}" alt="Detected Image">
            `;

            // Add tumor description
            const tumorDescriptions = {
                glioma: `
                    <p>Gliomas are tumors that arise from glial cells in the brain or spine. They can be aggressive and are often classified by their grade.</p>
                    <p>Treatment options may include surgery, radiation therapy, and chemotherapy, depending on the type and grade of the glioma.</p>
                `,
                meningioma: `
                    <p>Meningiomas are usually benign tumors that develop from the meninges, the protective membranes covering the brain and spinal cord.</p>
                    <p>They can cause symptoms by pressing on nearby brain tissue, and treatment often involves surgical removal.</p>
                `,
                notumor: `
                    <p>No tumor was detected in the image. This indicates that the examined tissue is healthy.</p>
                    <p>Regular check-ups and imaging studies are essential to monitor health, especially if symptoms persist.</p>
                `,
                pituitary: `
                    <p>Pituitary tumors, or adenomas, are growths that occur in the pituitary gland, which is located at the base of the brain.</p>
                    <p>They can affect hormonal levels and may lead to various health issues; treatment often includes surgery or medication.</p>
                `
            };

            // Check if the tumor type exists in the descriptions
            const description = tumorDescriptions[data.folder_name.toLowerCase()] || "<p>No additional information available.</p>";
            resultDiv.innerHTML += description; // Add the description to the result div

            // Ensure the result div is accessible
            resultDiv.style.display = 'block';
        })
        .catch(error => {
            console.error('Fetch operation error:', error);
        });
    });
});
