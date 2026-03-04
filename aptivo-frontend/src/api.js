import axios from 'axios';

const API_BASE_URL = '/api';

export const extractMCQs = async (files, apiKey) => {
    const formData = new FormData();
    files.forEach((file) => {
        formData.append('files', file);
    });

    try {
        const response = await axios.post(`${API_BASE_URL}/extract`, formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
                'X-API-Key': apiKey,
            },
            timeout: 1200000, // 20 minutes
        });
        return response.data;
    } catch (error) {
        if (error.response && error.response.data && error.response.data.detail) {
            throw new Error(error.response.data.detail);
        }
        throw new Error('Failed to extract MCQs');
    }
};

export const downloadExcel = async (mcqs) => {
    try {
        const response = await axios.post(`${API_BASE_URL}/download`, { mcqs }, {
            responseType: 'blob',
        });

        const url = window.URL.createObjectURL(new Blob([response.data]));
        const link = document.createElement('a');
        link.href = url;
        link.setAttribute('download', 'APTIVO_MCQs.xlsx');
        document.body.appendChild(link);
        link.click();
        link.parentNode.removeChild(link);
    } catch (error) {
        throw new Error('Failed to download Excel file');
    }
};
